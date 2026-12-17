"""R247 SENTINEL — God-Eye error-hunter: har 20 min, sab brains milke.

User ka order: "sab brains milke ek sath dekhe, ek decision pe aake theek kare,
jad se nikal de" — Studio nahi, apne brains:
  1. naye errors scan karo (errors.jsonl, last sentinel run ke baad)
  2. naye errors ho to SAB brains (God-Eye council) ek sath vote karte hain:
     root cause + fix-type (safe-auto | patch | manual)
  3. safe-auto: brain cooldown / work interval bump turant apply
     patch: unified diff -> sentinel/auto-fix branch -> draft PR
  4. Telegram pe message: "found this error + resolved it" (sirf naya/fix pe)
  5. daily summary: UTC din ka pehla run pe kal ka report
Guards: min 60-min council gap, dedupe, max 1 fix/run, patch <=120 lines.
"""

import asyncio
import hashlib
import json
import os
import re
import time
from datetime import datetime, timezone

import httpx

import config

STATE_DIR = os.path.join(config.STATE_DIR, "sentinel")
STATE_PATH = os.path.join(STATE_DIR, "state.json")
RECO_PATH = os.path.join(STATE_DIR, "recommendations.jsonl")
THREAT_MODEL = "THREAT-MODEL.md"
COUNCIL_GAP_S = 3600
MAX_PATCH_LINES = 120
MAX_ERROR_GROUPS = 10

_SEVERITY = ("critical", "high", "medium", "low", "informational", "none")

_ATTACK_HINTS = (
    "Is bot ke liye focus classes (THREAT-MODEL.md W1-W6): "
    "access-control bypass (naya handler bina owner-gate?), "
    "secret leakage (log/state/commit me token?), "
    "BUY-funnel business logic (replay/price/double-delivery?), "
    "injection (LLM/web text -> HTML/shell/path?), "
    "CI abuse (patch me .github ya secret?), "
    "resource exhaustion (loop/PUT-storm/unbounded state?)."
)


def _threat_focus() -> str:
    """THREAT-MODEL.md ke Wanted/Not-wanted lines - council ko owners' priorities."""
    try:
        with open(THREAT_MODEL, encoding="utf-8") as handle:
            lines = [
                ln.strip() for ln in handle
                if ln.strip().startswith(("- W", "- N")) and ":" in ln
            ]
        wanted = " | ".join([ln for ln in lines if ln.startswith("- W")][:6])[:500]
        not_wanted = " | ".join([ln for ln in lines if ln.startswith("- N")][:4])[:250]
        return f"WANTED: {wanted} || NOT-WANTED (drop in-class candidates): {not_wanted}"
    except OSError:
        return ""


def _load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {"last_ts": "", "seen": {}, "last_council": 0.0, "last_summary_day": ""}


def _save_state(state: dict) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(STATE_PATH, "w", encoding="utf-8") as handle:
            json.dump(state, handle)
    except OSError:
        pass


def _new_errors(state: dict) -> list[dict]:
    try:
        import errorbox

        entries = errorbox.load_errors(500)
    except Exception:
        return []
    last_ts = state.get("last_ts", "")
    fresh = []
    for e in entries:
        ts = str(e.get("ts", ""))
        if not ts or ts <= last_ts:
            continue
        detail = str(e.get("detail", ""))[:160]
        digest = hashlib.sha256(f"{e.get('work')}:{detail}".encode()).hexdigest()[:12]
        seen_count = int((state.get("seen") or {}).get(digest, 0))
        if seen_count >= 2:
            continue
        fresh.append({"ts": ts, "work": e.get("work", "?"), "detail": detail, "digest": digest, "count": seen_count})
    return fresh


def _group_errors(errors: list[dict]) -> list[dict]:
    groups: dict[str, dict] = {}
    for e in errors:
        key = f"{e['work']}:{e['detail'][:80]}"
        if key not in groups:
            groups[key] = {"work": e["work"], "sample": e["detail"], "ts": e["ts"], "n": 0, "digests": []}
        groups[key]["n"] += 1
        groups[key]["digests"].append(e["digest"])
    ranked = sorted(groups.values(), key=lambda g: -g["n"])
    return ranked[:MAX_ERROR_GROUPS]


def _majority(answers: dict) -> dict:
    import collections

    root_counts = collections.Counter()
    fix_counts = collections.Counter()
    conf_counts = collections.Counter()
    sev_counts = collections.Counter()
    patches = []
    for name, text in answers.items():
        match = re.search(r"\{.*\}", text, re.S)
        if not match:
            continue
        try:
            data = json.loads(match.group(0))
        except ValueError:
            continue
        root_counts[str(data.get("root_cause", ""))[:140]] += 1
        fix_counts[str(data.get("fix_type", "manual")).lower()] += 1
        sev = str(data.get("severity", "none")).lower()
        sev_counts[_SEVERITY.index(sev) if sev in _SEVERITY else _SEVERITY.index("none")] += 1
        conf = str(data.get("confidence", "needs_validation")).lower()
        conf_counts["confirmed" if conf == "confirmed" else "needs_validation"] += 1
        if data.get("patch"):
            patches.append(str(data["patch"]))
    if not root_counts:
        return {"fix_type": "manual", "root_cause": "", "patch": "", "confidence": "needs_validation"}
    fix_type = fix_counts.most_common(1)[0][0]
    if fix_type not in ("safe", "patch", "manual"):
        fix_type = "manual"
    confidence = conf_counts.most_common(1)[0][0]
    if confidence != "confirmed":
        fix_type = "manual"
    root = root_counts.most_common(1)[0][0]
    patch = patches[0] if fix_type == "patch" and patches else ""
    severity = _SEVERITY[sev_counts.most_common(1)[0][0]] if confidence == "confirmed" else "none"
    return {
        "fix_type": fix_type, "root_cause": root, "patch": patch,
        "votes": len(answers), "confidence": confidence, "severity": severity,
    }


async def _second_check(decision: dict, groups: list[dict]) -> bool:
    """security-audit skill: har fix pe fresh independent verification - majority no ho to fix drop."""
    from llm import council

    detail = decision.get("patch") or str(decision.get("fix_action", ""))
    question = (
        "SENTINEL SECOND CHECK - ek aur brain-council ne ye fix propose kiya hai:\n"
        f"Errors: {groups[0]['sample'][:110]}\n"
        f"Root cause: {decision.get('root_cause', '')[:150]}\n"
        f"Proposed fix (pehli 900 chars):\n{detail[:900]}\n\n"
        "Verify karo: kya ye fix us root cause ko sach me theek karta hai, smallest effective hai, "
        "aur kuch tod nahi sakta? Sirf JSON: {\"verify\": \"yes\" | \"no\", \"reason\": \"ek line\"}"
    )
    try:
        verdict = await council(question)
    except Exception:
        return False
    yes = no = 0
    for text in (verdict.get("answers") or {}).values():
        match = re.search(r"\{.*\}", text, re.S)
        if not match:
            continue
        try:
            data = json.loads(match.group(0))
        except ValueError:
            continue
        if str(data.get("verify", "")).lower() == "yes":
            yes += 1
        else:
            no += 1
    return yes > no and yes >= 2


async def _council_verdict(groups: list[dict]) -> dict:
    from llm import council

    listing = "\n".join(
        f"- [{g['work']}]: x{g['n']}: {g['sample'][:110]}" for g in groups
    )
    focus = _threat_focus()
    question = (
        "SENTINEL ERROR REVIEW - live earning bot ke naye errors:\n"
        f"{listing}\n\n"
        + (f"Owners' threat-model focus (Wanted/Not-wanted):\n{focus}\n\n" if focus else "")
        + _ATTACK_HINTS + "\n\n"
        "Sab brains INDEPENDENT verdict do (security-audit methodology). Sirf JSON return karo:\n"
        '{"root_cause": "ek line: boundary + concrete result (error log ke EVIDENCE se, guess nahi)", '
        '"confidence": "confirmed" | "needs_validation", '
        '"severity": "critical" | "high" | "medium" | "low" | "informational" | "none", '
        '"fix_type": "safe" | "patch" | "manual", '
        '"fix_action": "safe ho to kaunsa: cooldown_brain:<brain-name> YA slow_work:<work-name> (30 min extra) YA none", '
        '"patch": "sirf patch type me: unified diff, max 120 lines, ya empty"}\n'
        "Rules (cloudflare/security-audit-skill core principles):\n"
        "- confidence=confirmed SIRF tab jab root cause error-log lines me dikh raha ho (bounded evidence). "
        "Andaaza ho, ya evidence incomplete ho, to needs_validation - uspe koi fix nahi hota, sirf report.\n"
        "- severity SIRF confirmed pe; severity kabhi demonstrated-impact se upar nahi ja sakti. "
        "Anchors: high = control fully defeat (auth bypass, secret exfil), medium = real violation limited blast, "
        "low = minimal gain, informational = prerequisite observation. Concrete damage bol nahi sakte to niche.\n"
        "- fix_type=safe sirf tab jab fix sirf brain-cooldown ya work-interval slow ho. "
        "Code change chahiye to patch - aur patch SMALLEST EFFECTIVE ho: invariant ke last trusted decision "
        "point pe narrowest change, generic hardening nahi.\n"
        "Config/secret/key missing ho to manual (owner ka kaam). "
        "Patch me kabhi secrets, tokens, ya .github/ workflows mat chhedo."
    )
    try:
        verdict = await council(question)
    except Exception:
        return {"fix_type": "manual", "root_cause": "", "patch": ""}
    return _majority(verdict.get("answers") or {})


def _apply_safe(decision: dict) -> str:
    action = str(decision.get("fix_action", "") or "").strip()
    if action.startswith("cooldown_brain:"):
        name = action.split(":", 1)[1].strip()
        try:
            from llm import _mark_brain_fail

            _mark_brain_fail(name)
            return f"brain {name} ko 1h cooldown me daal diya"
        except Exception:
            return "cooldown apply fail"
    if action.startswith("slow_work:"):
        name = action.split(":", 1)[1].strip()
        try:
            from settings import Settings

            overrides = Settings()
            current = overrides.get(name, "interval_seconds") or 0
            current = int(current) if current else 0
            new = max(current, 1800) + 1800
            overrides.set(name, "interval_seconds", new)
            return f"{name} ka interval {new}s pe slow kiya (reversible)"
        except Exception:
            return "interval slow fail"
    return ""


def _apply_patch(decision: dict) -> tuple[str, str]:
    patch = decision.get("patch", "")
    if not patch or len(patch.splitlines()) > MAX_PATCH_LINES:
        return "", "patch khali ya bahut bada"
    if re.search(r"\.github/|secret|token|NSEC|NSEC_KEY", patch, re.I):
        return "", "patch me guarded area - PR nahi banaya"
    import subprocess

    branch = f"sentinel/auto-fix-{int(time.time())}"
    try:
        subprocess.run(["git", "checkout", "-b", branch], check=True, capture_output=True, timeout=30)
        proc = subprocess.run(["git", "apply", "--whitespace=nowarn", "-"], input=patch, text=True, capture_output=True, timeout=30)
        if proc.returncode != 0:
            subprocess.run(["git", "checkout", "-"], capture_output=True, timeout=10)
            subprocess.run(["git", "checkout", config.GITHUB_BRANCH], capture_output=True, timeout=30)
            return "", f"patch apply fail: {proc.stderr[:120]}"
        subprocess.run(["git", "add", "-A"], check=True, capture_output=True, timeout=30)
        subprocess.run(["git", "commit", "-m", f"sentinel auto-fix: {decision.get('root_cause', '')[:60]}"], check=True, capture_output=True, timeout=30)
        subprocess.run(["git", "push", "-u", "origin", branch], check=True, capture_output=True, timeout=60)
        pr = _open_pr(branch, decision)
        subprocess.run(["git", "checkout", config.GITHUB_BRANCH], capture_output=True, timeout=30)
        return pr, ""
    except Exception as exc:
        return "", f"patch flow fail: {type(exc).__name__}: {str(exc)[:100]}"


def _open_pr(branch: str, decision: dict) -> str:
    import subprocess

    try:
        proc = subprocess.run(
            ["gh", "pr", "create", "--repo", config.GITHUB_REPO, "--draft", "--head", branch,
             "--base", config.GITHUB_BRANCH,
             "--title", f"SENTINEL auto-fix: {decision.get('root_cause', '')[:70]}",
             "--body", f"God-Eye council vote ka patch. Root cause: {decision.get('root_cause', '')}. "
                       f"Votes: {decision.get('votes', '?')}. Review karke merge karo."],
            capture_output=True, text=True, timeout=60,
            env={**os.environ, "GH_TOKEN": os.environ.get("GITHUB_TOKEN", "")},
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip().splitlines()[-1]
        return f"(PR fail: {proc.stderr[:100]}) - branch {branch} pe commit hai"
    except Exception as exc:
        return f"(PR fail: {type(exc).__name__}) - branch {branch} pe commit hai"


def _telegram_send(text: str) -> None:
    token = config.TELEGRAM_BOT_TOKEN
    if not token:
        return
    chat = None
    try:
        import router

        if router.get_route("errors") is not None:
            router.send_lane("errors", text.replace("<b>", "").replace("</b>", ""))
            return
    except Exception:
        pass
    try:
        from main import load_chat_id

        chat = load_chat_id()
    except Exception:
        chat = None
    if not chat and config.CHAT_ID:
        chat = config.CHAT_ID
    if not chat:
        return
    try:
        httpx.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat, "text": text[:4000], "parse_mode": "HTML"},
            timeout=20,
        )
    except Exception:
        pass


def _daily_summary(state: dict) -> bool:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if state.get("last_summary_day") == today:
        return False
    state["last_summary_day"] = today
    try:
        import errorbox

        errors = errorbox.load_errors(500)
        yday = (datetime.now(timezone.utc) - __import__("datetime").timedelta(days=1)).strftime("%Y-%m-%d")
        count = sum(1 for e in errors if str(e.get("ts", "")).startswith(yday))
        _telegram_send(
            f"\U0001f4ca <b>SENTINEL daily</b> ({yday}): {count} errors pakde. "
            "Naye/fix wale alag messages aa chuke. Bot chal raha hai."
        )
        return True
    except Exception:
        return False


def _record_recommendation(decision: dict, groups: list[dict], result: str) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        entry = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "root_cause": decision.get("root_cause", ""),
            "fix_type": decision.get("fix_type", ""),
            "confidence": decision.get("confidence", ""),
            "severity": decision.get("severity", "none"),
            "result": result,
            "errors": [g["sample"][:100] for g in groups[:5]],
            "votes": decision.get("votes", 0),
        }
        with open(RECO_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError:
        pass


async def run_sentinel() -> dict:
    state = _load_state()
    summary_sent = _daily_summary(state)
    fresh = _new_errors(state)
    now = time.time()
    result = {"new_errors": len(fresh), "council": False, "action": "", "messaged": False}
    if not fresh:
        state["last_ts"] = state.get("last_ts", "") or _latest_ts(fresh)
        _save_state(state)
        return result
    latest = max(e["ts"] for e in fresh)
    if now - float(state.get("last_council", 0)) < COUNCIL_GAP_S:
        result["action"] = "council gap - agle run me vote hoga (last_ts abhi nahi badhaya)"
        return result
    state["last_ts"] = latest
    for e in fresh:
        state.setdefault("seen", {})[e["digest"]] = e["count"] + 1
    state["last_council"] = now
    _save_state(state)

    groups = _group_errors(fresh)
    if not groups:
        return result
    result["council"] = True
    decision = await _council_verdict(groups)
    applied = ""
    if decision.get("fix_type") in ("safe", "patch") and not await _second_check(decision, groups):
        decision["fix_type"] = "manual"
        result["action"] = f"second check fail - fix drop kiya (needs_validation): {decision.get('root_cause', '')[:100]}"
    elif decision.get("fix_type") == "safe":
        applied = _apply_safe(decision)
        if applied:
            result["action"] = applied
    elif decision.get("fix_type") == "patch":
        pr, err = _apply_patch(decision)
        result["action"] = pr or f"patch fail: {err}"
    else:
        if not result["action"]:
            result["action"] = f"manual: {decision.get('root_cause', '')[:120]}"

    sev_emoji = {"critical": "\U0001f7e0", "high": "\u26a0\ufe0f", "medium": "\U0001f53b", "low": "\U0001f53a", "informational": "\u2139\ufe0f", "none": ""}
    sev_tag = f" {sev_emoji.get(decision.get('severity', 'none'), '')} <b>severity: {decision.get('severity', 'none')}</b>" if decision.get("severity", "none") != "none" else ""
    msg = (
        f"\U0001f6e1\ufe0f <b>SENTINEL</b> (God-Eye, {decision.get('votes', '?')} brains)"
        f"{sev_tag} ({decision.get('confidence', '')})\n"
        f"\U0001f195 <b>Error mila:</b> {groups[0]['sample'][:150]}"
        + (f" (+{len(fresh) - 1} aur)" if len(fresh) > 1 else "")
        + f"\n\U0001f50d <b>Jad:</b> {decision.get('root_cause', '')[:200] or '(council ne nahi pakda)'}\n"
    )
    if decision.get("fix_type") == "safe" and applied:
        msg += f"\u2705 <b>Resolve ho gaya:</b> {applied}"
    elif decision.get("fix_type") == "patch" and result["action"].startswith("http"):
        msg += f"\u2705 <b>Patch PR:</b> {result['action']}"
    elif decision.get("fix_type") == "patch":
        msg += f"\u26a0\ufe0f Patch apply nahi hua: {result['action'][:150]}"
    else:
        msg += f"\U0001f449 <b>Manual (tera kaam):</b> {result['action'][:150]}"
    _telegram_send(msg)
    result["messaged"] = True
    _record_recommendation(decision, groups, result["action"])
    return result


def _latest_ts(errors: list[dict]) -> str:
    if not errors:
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    return max(e["ts"] for e in errors)


def main() -> None:
    result = asyncio.run(run_sentinel())
    print(json.dumps(result))


if __name__ == "__main__":
    main()

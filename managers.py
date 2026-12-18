"""Per-work independent managers.

Har work ka apna manager:
1. Apni website ke errors/fails (bomb report + errors ledger) ghoorta hai.
2. Har fail ki wajah note karta hai - report ready rakhta hai state/managers/<work>.md.
3. Jo fix khud ho sakta hai (rate-limit pace, transient retry) wo khud karta hai.
4. Jo fix nahi ho sakta (key missing, setup) wo escalate karta hai - human/manual.
"""

import json
import os
import time

import config
import errorbox

MANAGERS_DIR = os.path.join(config.STATE_DIR, "managers")
STATE_PATH = os.path.join(config.STATE_DIR, "state.json")

RATE_MARKERS = ("rate limit", "429", "quota", "too many", "cooldown")
TRANSIENT_MARKERS = (
    "timeout",
    "timed out",
    "connection",
    "network",
    "502",
    "503",
    "504",
    "ssl",
    "temporarily",
)
SETUP_MARKERS = (
    "key missing",
    "setup",
    "secret",
    "token missing",
    "not configured",
    "add secret",
    "no_",
    "unauthorized",
    "unable to authenticate",
    "invalid oauth",
    "401",
    "http 403",
)
MAX_INTERVAL = 86400


def _load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError) as exc:
        errorbox.record_error(
            "managers",
            f"state.json unreadable - managers blind run: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state_store.save next run pe repair karega",
        )
        return {}


def classify(detail: str) -> tuple[str, str]:
    low = detail.lower()
    if any(m in low for m in SETUP_MARKERS):
        return "manual", "key/secret ya setup chahiye - manager fix nahi kar sakta, over to human/manual"
    if any(m in low for m in RATE_MARKERS):
        return "autofix", "pace slow karunga (interval badha)"
    if any(m in low for m in TRANSIENT_MARKERS):
        return "autofix", "transient - agle run me auto-retry hoga"
    return "escalate", "unknown reason - over to human/manual deep-check"


def _current_interval(work: str) -> int:
    try:
        import works

        for w in works.CATALOG:
            if w.name == work:
                return w.interval_seconds
    except Exception as exc:
        errorbox.record_error(
            "managers",
            f"works catalog load fail ({work}): {type(exc).__name__}: {str(exc)[:100]}",
            heal="works.py check karo - pace fix iske bina skip hoga",
        )
    return 0


def _apply_pace_fix(work: str, detail: str) -> str:
    try:
        import settings as settings_mod

        store = settings_mod.Settings()
        current = store.get(work, "interval_seconds") or _current_interval(work)
        if current <= 0:
            return "pace fix skip (interval unknown)"
        new = min(int(current * 1.5), MAX_INTERVAL)
        if new <= current:
            return f"pace already max ({current}s)"
        store.set(work, "interval_seconds", new)
        errorbox.record_event(
            "manager_fix", work, f"rate-limit fix: interval {current}s -> {new}s ({detail[:100]})"
        )
        return f"interval {current}s -> {new}s (agla run slow chalga)"
    except Exception as exc:
        errorbox.record_error(
            "managers",
            f"pace fix fail ({work}): {type(exc).__name__}: {str(exc)[:100]}",
            heal="overrides.json writable hai? settings module check karo",
        )
        return f"pace fix fail: {type(exc).__name__}: {str(exc)[:80]}"


def _apply_fix(work: str, kind: str, detail: str) -> str:
    if "rate" in detail.lower() or "429" in detail.lower() or "quota" in detail.lower():
        return _apply_pace_fix(work, detail)
    return "retry built-in hai (3x) - agle run me khud try hoga"


def collect_errors(work: str) -> list:
    return [e for e in errorbox.load_errors(400) if e.get("work") == work]


def collect_events(work: str) -> list:
    try:
        msgs = errorbox.load_messages(200)
    except Exception as exc:
        errorbox.record_error(
            "managers",
            f"messages ledger load fail ({work}): {type(exc).__name__}: {str(exc)[:100]}",
            heal="state/messages.jsonl check karo",
        )
        return []
    out = []
    for m in msgs:
        if m.get("work") == work or m.get("target") == work:
            out.append(m)
    return out


_ESCALATE_WINDOW_SECONDS = 12 * 3600
_ESCALATE_MAX_PER_WINDOW = 3


def _norm_detail(text: str) -> str:
    import re

    return " ".join(re.sub(r"\d+", "N", (text or "").lower()).split())


def _escalate_once(work: str, detail: str) -> None:
    try:
        cutoff = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - _ESCALATE_WINDOW_SECONDS))
        seen = 0
        for ev in collect_events(work):
            if ev.get("type") != "manager_escalate" or ev.get("ts", "") < cutoff:
                continue
            seen += 1
            if _norm_detail(ev.get("detail", ""))[:160] == _norm_detail(detail)[:160]:
                return
        if seen >= _ESCALATE_MAX_PER_WINDOW:
            return
    except Exception:
        pass
    errorbox.record_event("manager_escalate", work, detail)


def run_manager(work: str, state: dict | None = None, deadline: float | None = None) -> dict:
    try:
        return _run_manager_inner(work, state)
    except Exception as exc:
        import errorbox

        errorbox.record_error("managers", f"run_manager fail ({work}): {type(exc).__name__}: {str(exc)[:120]}")
        return {"work": work, "path": "", "error": str(exc)[:120]}


def _run_manager_inner(work: str, state: dict | None = None) -> dict:
    state = state or _load_state()
    errors = collect_errors(work)
    events = collect_events(work)
    today = state.get("today") or {}
    posted = (today.get("posted") or {}).get(work, 0) or 0
    failed = (today.get("failed") or {}).get(work, 0) or 0
    draft = (today.get("draft") or {}).get(work, 0) or 0

    rows = []
    counts = {"autofix": 0, "manual": 0, "escalate": 0}
    for e in errors[-10:]:
        kind, duty = classify(e.get("detail", ""))
        counts[kind] += 1
        action = ""
        if kind == "autofix":
            action = _apply_fix(work, kind, e.get("detail", ""))
        elif kind == "manual":
            action = "escalated: human/human ko over (report me likha hai)"
            _escalate_once(work, f"{e.get('detail', '')[:120]} -> human/manual")
        else:
            action = "escalated: human deep-check pending"
            _escalate_once(work, f"unknown fail: {e.get('detail', '')[:120]}")
        rows.append(
            {
                "ts": e.get("ts", "?"),
                "detail": e.get("detail", "")[:200],
                "heal": e.get("heal", ""),
                "kind": kind,
                "duty": duty,
                "action": action,
            }
        )

    try:
        os.makedirs(MANAGERS_DIR, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(MANAGERS_DIR, f"{work}.md")
    ist = time.strftime("%H:%M", time.gmtime(time.time() + 5 * 3600 + 30 * 60))
    lines = [
        f"# 🧑‍💼 MANAGER: {work}",
        "",
        f"Updated: {ist} IST | Aaj: {posted} posted / {failed} failed / {draft} draft",
        f"Errors (ledger): {len(errors)} | Events: {len(events)} | autofix {counts['autofix']} / manual {counts['manual']} / escalate {counts['escalate']}",
        "",
    ]
    if rows:
        lines.append(f"## Fails & wajah ({len(rows)} recent)")
        lines.append("")
        for r in rows:
            lines.append(f"- [{r['ts'][:16]}] {r['detail']}")
            lines.append(f"  - wajah ({r['kind']}): {r['duty']}")
            if r["heal"]:
                lines.append(f"  - heal: {r['heal'][:150]}")
            lines.append(f"  - manager action: {r['action']}")
            lines.append("")
        lines.append("")
    else:
        lines.append("## Koi fail nahi ✅")
        lines.append("")
    if failed > posted and failed > 0:
        lines.append("⚠️ Aaj fails > posts - upar wale fails ki wajah yahi hai, pehla fix karo.")
        lines.append("")
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    except OSError as exc:
        errorbox.record_error(
            work, f"manager report write fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle run pe dobara try hoga",
        )

    return {
        "work": work,
        "path": path,
        "errors": len(errors),
        "posted": posted,
        "failed": failed,
        **counts,
    }


def _all_works() -> list:
    names = []
    try:
        import works

        names = [w.name for w in works.CATALOG]
    except Exception as exc:
        errorbox.record_error(
            "managers",
            f"works catalog unavailable - dynamic managers only: {type(exc).__name__}: {str(exc)[:100]}",
            heal="works.py import error dekho",
        )
    fresh_cutoff = time.strftime(
        "%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 72 * 3600)
    )
    for e in errorbox.load_errors(400):
        w = e.get("work", "")
        if w and w not in names and str(e.get("ts", "")) >= fresh_cutoff:
            names.append(w)
    return names


def run_all(deadline: float | None = None) -> list:
    state = _load_state()
    reports = []
    all_works = _all_works()
    if not all_works:
        errorbox.record_error(
            "managers",
            "run_all: ek bhi work nahi mila - catalog + ledger dono khali",
            heal="works.py aur state/errors.jsonl dono check karo",
        )
    for work in all_works:
        if deadline is not None and time.monotonic() > deadline:
            errorbox.record_event(
                "runs",
                f"managers deadline se kata — {len(all_works) - len(reports)} works agli cycle me",
            )
            break
        try:
            reports.append(run_manager(work, state, deadline=deadline))
        except Exception as exc:
            errorbox.record_error(
                "managers", f"manager {work} run fail: {type(exc).__name__}: {str(exc)[:120]}"
            )
    return reports


def summary_text(reports: list) -> str:
    if not reports:
        return "Managers: koi report nahi (sab shant ✅)"
    worst = sorted(reports, key=lambda r: -(r["failed"] + r["errors"]))
    lines = ["🧑‍💼 MANAGERS REPORT (har website ka apna manager)", ""]
    for i, r in enumerate(worst, 1):
        status = "🔴" if (r["failed"] > r["posted"] and r["failed"] > 0) else ("🟡" if r["errors"] else "🟢")
        lines.append(
            f"{i:2}. {status} {r['work']}: aaj {r['posted']}✓/{r['failed']}✗ | "
            f"errors {r['errors']} | fix {r['autofix']} | manual {r['manual']} | escalate {r['escalate']}"
        )
    lines.append("")
    lines.append("Detail: /manager <work-name>  (jaise /manager devto)")
    return "\n".join(lines)


def report_text(work: str) -> str:
    path = os.path.join(MANAGERS_DIR, f"{work}.md")
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as handle:
                return handle.read()[:3900]
        except OSError:
            pass
    report = run_manager(work)
    try:
        with open(report["path"], encoding="utf-8") as handle:
            return handle.read()[:3900]
    except (OSError, KeyError):
        return ""

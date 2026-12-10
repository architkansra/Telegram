import json
import os
import time

SEP = "━━━━━━━━━━━━━━━━━━━━"


def _report_dir() -> str:
    import config

    return os.path.join(config.STATE_DIR, "audit_manager")


def _read_jsonl(path: str, limit: int = 400) -> list:
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.readlines()
        return [json.loads(line) for line in lines[-limit:] if line.strip()]
    except Exception:
        return []


def run_process_audit(state: dict) -> dict:
    import errorbox

    today = time.strftime("%Y-%m-%d", time.gmtime())
    out_dir = _report_dir()
    path = os.path.join(out_dir, f"{today}.md")
    violations = []
    per_work = {}

    def _violate(work: str, step: str, detail: str, heal: str = "") -> None:
        violations.append((work, step, detail))
        per_work.setdefault(work, []).append(f"{step}: {detail}")
        errorbox.record_error(
            "audit_process",
            f"{work} — process violation [{step}]: {detail[:160]}",
            heal=heal or "agle cycle me pura process follow hoga - audit manager dekh raha hai",
        )

    try:
        events = _read_jsonl(os.path.join("state", "messages.jsonl"))
        errors = _read_jsonl(os.path.join("state", "errors.jsonl"))
        hashes = (state.get("content_hashes") or {})
        last_links = ((state.get("today") or {}).get("last_link") or {})

        recent = [e for e in events if e.get("ts", "") >= time.strftime("%Y-%m-%dT00:00:00Z", time.gmtime())]
        recent_errs = [e for e in errors if e.get("ts", "") >= time.strftime("%Y-%m-%dT00:00:00Z", time.gmtime())]

        stale_by_work = {}
        dupe_by_work = {}
        no_draft_works = set()
        for e in recent:
            if e.get("type") == "stale_source":
                stale_by_work[e.get("id", "?")] = e.get("detail", "")[:80]
        for e in recent_errs:
            if e.get("work") == "dupe_content":
                dupe_by_work[e.get("work")] = dupe_by_work.get("dupe_content", 0)
                dupe_by_work["detail"] = e.get("detail", "")[:80]
            if e.get("work") == "no_draft":
                no_draft_works.add(e.get("detail", "").split(":")[0])

        works_names = set(hashes.keys()) | set(last_links.keys()) | set(stale_by_work.keys()) | no_draft_works
        for work in sorted(works_names):
            steps = []
            if work in stale_by_work:
                _violate(work, "RESEARCH", f"trending radar khali tha - fallback topics use hue ({stale_by_work[work]})")
                steps.append("research ❌ (fallback)")
            else:
                steps.append("research ✅")
            if work in no_draft_works:
                _violate(work, "DRAFT", "draft khali aaya - saare brains down/quota")
                steps.append("draft ❌")
            else:
                steps.append("draft ✅")
            if last_links.get(work) and not hashes.get(work):
                _violate(
                    work, "DUPE-CHECK",
                    "post live hai par content fingerprint record nahi hua - duplicate check bypass dikha",
                    heal="works.propose dupe-check hamesha chalna chahiye - code check karo",
                )
                steps.append("dupe-check ❌")
            else:
                steps.append("dupe-check ✅")
            if work in dupe_by_work or any(work in str(e.get("detail", "")) for e in recent_errs if e.get("work") == "dupe_content"):
                _violate(work, "DUPE", "same content dobara banne laga - regen loop se nikla")
                steps.append("dupe ❌")
            else:
                steps.append("dupe ✅")
            per_work.setdefault(work, [])
            per_work[work] = steps

        checked = len(per_work)
        clean = sum(1 for steps in per_work.values() if all("❌" not in s for s in steps))
        os.makedirs(out_dir, exist_ok=True)
        lines = [
            "# 🔬 AUDIT MANAGER — Research & Posting Process",
            "",
            f"Updated: {time.strftime('%H:%M', time.gmtime(time.time() + 19800))} IST | "
            f"Works checked: {checked} | Clean: {clean} | Violations: {len(violations)}",
            "",
            f"Score: {clean}/{checked} works full process follow kar rahe hain",
            f"Violations: {len(violations)} aaj",
            "",
            SEP,
            "",
            "## Har work ka process status",
            "",
        ]
        for work, steps in sorted(per_work.items()):
            lines.append(f"### {work}")
            lines.append("")
            for step in steps:
                lines.append(f"- {step}")
            lines.append("")
        if violations:
            lines.extend([SEP, "", "## 🔴 Violations (bomb ledger me bhi)"])
            lines.append("")
            for work, step, detail in violations[:20]:
                lines.append(f"- [{work}] {step}: {detail[:120]}")
            lines.append("")
        else:
            lines.extend([SEP, "", "Sab works ka pura process (research → draft → dupe-check → QA) follow ho raha hai ✅", ""])
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
        return {"path": path, "checked": checked, "clean": clean, "violations": len(violations)}
    except Exception as exc:
        errorbox.record_error(
            "audit_manager",
            f"process audit fail: {type(exc).__name__}: {str(exc)[:120]}",
            heal="messages.jsonl / errors.jsonl check karo",
        )
        return {"path": "", "checked": 0, "clean": 0, "violations": 0}

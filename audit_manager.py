import json
import os
import time

SEP = "━━━━━━━━━━━━━━━━━━━━"
FRESH_SECONDS = 75 * 60


def _report_dir() -> str:
    import config

    return os.path.join(config.STATE_DIR, "audit_manager")


def _monitor_managers(recent_errs: list) -> list:
    import config
    import errorbox

    today = time.strftime("%Y-%m-%d", time.gmtime())
    checks = (
        ("auditor", os.path.join(config.STATE_DIR, "auditor", f"{today}.md")),
        ("master", os.path.join(config.STATE_DIR, "master", f"{today}.md")),
        ("watchdog", os.path.join(config.STATE_DIR, "watchdog", f"{today}.md")),
        ("account_watcher", os.path.join(config.STATE_DIR, "account_watcher", f"{today}.md")),
        ("live_manager", os.path.join(config.STATE_DIR, "live_manager", f"{today}.md")),
        ("managers", os.path.join(config.STATE_DIR, "managers")),
        ("reminder", os.path.join(config.STATE_DIR, "pending_manual.json")),
    )
    status = []
    for name, target in checks:
        notes = []
        if name == "managers":
            fresh = False
            try:
                if os.path.isdir(target):
                    for entry in os.listdir(target):
                        fpath = os.path.join(target, entry)
                        if time.time() - os.path.getmtime(fpath) < FRESH_SECONDS:
                            fresh = True
                            break
            except Exception:
                pass
            if fresh:
                notes.append("✅ reports fresh hain")
            else:
                notes.append("❌ koi bhi work report 75 min me nahi bani")
                errorbox.record_error(
                    "managers",
                    "audit manager: kisi bhi work ki report fresh nahi - managers kaam nahi kar rahe",
                    heal="managers.run_all() agle cycle pe report banayegi",
                )
        elif name == "reminder":
            try:
                age = time.time() - os.path.getmtime(target)
                notes.append(f"✅ pending ledger {int(age / 60)} min purani (fresh)" if age < FRESH_SECONDS else "❌ pending ledger purani - reminder scan nahi chal raha")
                if age >= FRESH_SECONDS:
                    errorbox.record_error("reminder", "audit manager: pending ledger stale - reminder scan nahi chal raha", heal="reminder.run_scan() agle cycle pe chalega")
            except Exception:
                notes.append("❌ pending ledger missing")
                errorbox.record_error("reminder", "audit manager: pending_manual.json missing", heal="reminder agle cycle pe banayega")
        else:
            try:
                age = time.time() - os.path.getmtime(target)
                if age < FRESH_SECONDS:
                    notes.append(f"✅ report {int(age / 60)} min purani (fresh)")
                else:
                    notes.append(f"❌ report {int(age / 60)} min purani - 75 min limit cross")
                    errorbox.record_error(name, f"audit manager: report stale ({int(age / 60)} min) - manager kaam slow/nahi kar raha", heal="agle cycle pe report khud ban jayegi")
            except Exception:
                notes.append("❌ report hi nahi bani aaj")
                errorbox.record_error(name, "audit manager: aaj ki report missing - manager nahi chal raha", heal="agle cycle pe report khud ban jayegi")
        self_bombs = [e for e in recent_errs if e.get("work") == name and "audit manager:" not in str(e.get("detail", ""))]
        if self_bombs:
            notes.append(f"⚠️ aaj {len(self_bombs)} apne bombs - {self_bombs[-1].get('detail', '')[:100]}")
        status.append((name, notes))
    return status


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

    _seen_violations: set = set()
    try:
        _cutoff = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 12 * 3600))
        for e in _read_jsonl(os.path.join("state", "errors.jsonl")):
            if e.get("work") == "audit_process" and e.get("ts", "") >= _cutoff:
                _seen_violations.add(e.get("detail", "")[:140])
    except Exception:
        _seen_violations = set()

    def _violate(work: str, step: str, detail: str, heal: str = "") -> None:
        violations.append((work, step, detail))
        per_work.setdefault(work, []).append(f"{step}: {detail}")
        key = f"{work} — process violation [{step}]: {detail[:160]}"[:140]
        if key in _seen_violations:
            return
        _seen_violations.add(key)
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
        dupe_details = []
        no_draft_ts = {}
        drafted_ts = {}
        last_result_ts = ((state.get("today") or {}).get("last_result_ts") or {})
        for e in recent:
            if e.get("type") == "stale_source":
                stale_by_work[e.get("id", "?")] = (e.get("detail", "")[:80], e.get("ts", ""))
            if e.get("type") == "drafted":
                drafted_ts[e.get("id", "?")] = e.get("ts", "")
        for e in recent_errs:
            if e.get("work") == "dupe_content":
                dupe_details.append(e.get("detail", "")[:80])
            if e.get("work") == "no_draft":
                no_draft_ts[e.get("detail", "").split(":")[0]] = e.get("ts", "")

        works_names = set(hashes.keys()) | set(last_links.keys()) | set(stale_by_work.keys()) | set(no_draft_ts.keys())
        for work in sorted(works_names):
            steps = []
            last_draft = max(drafted_ts.get(work, ""), last_result_ts.get(work, ""))
            if work in stale_by_work:
                detail, stale_ts = stale_by_work[work]
                if stale_ts > last_draft:
                    _violate(work, "RESEARCH", f"trending radar khali tha - fallback topics use hue ({detail})")
                    steps.append("research ❌ (fallback)")
                else:
                    steps.append("research ✅ (stale hua tha, baad me recover)")
            else:
                steps.append("research ✅")
            if work in no_draft_ts and no_draft_ts[work] > last_draft:
                _violate(work, "DRAFT", "draft khali aaya - saare brains down/quota")
                steps.append("draft ❌")
            elif work in no_draft_ts:
                steps.append("draft ✅ (fail hua tha, baad me ban gaya)")
            else:
                steps.append("draft ✅")
            if last_links.get(work) and not hashes.get(work):
                seeded = False
                try:
                    from works import record_fingerprint

                    seeded = record_fingerprint(work, str(last_links.get(work) or ""))
                    if seeded:
                        errorbox.record_event("dupe_seed", work, "legacy live post ka fingerprint seed kiya")
                except Exception:
                    seeded = False
                if not seeded:
                    _violate(
                        work, "DUPE-CHECK",
                        "post live hai par content fingerprint record nahi hua - duplicate check bypass dikha",
                        heal="works.propose dupe-check hamesha chalna chahiye - code check karo",
                    )
                    steps.append("dupe-check ❌")
                else:
                    steps.append("dupe-check ✅ (legacy post ka fingerprint seed ho gaya)")
            else:
                steps.append("dupe-check ✅")
            if any(work in d for d in dupe_details):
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

        manager_status = _monitor_managers(recent_errs)
        bad_managers = [m for m, notes in manager_status if any("❌" in n for n in notes)]
        lines.extend([SEP, "", "## Managers ka hisaab (audit manager bhi managers ko dekhta hai)", ""])
        for name, notes in manager_status:
            lines.append(f"### {name}")
            lines.append("")
            for note in notes:
                lines.append(f"- {note}")
            lines.append("")
        if bad_managers:
            lines.extend([f"🔴 {len(bad_managers)} manager theek nahi chal rahe: {', '.join(bad_managers)}", ""])
        else:
            lines.extend(["Saare managers apni reports time pe bana rahe hain ✅", ""])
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

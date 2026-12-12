"""Chief Auditor - managers ka manager.

Sab 22+ per-work managers ko audit karta hai:
1. Har manager ki report fresh hai? (stale = manager so raha hai)
2. Manager report aur errors ledger match karte hain? (mismatch = jhooth/lazy)
3. Koi catalog work ka manager missing?
4. Watchdog + bomb file fresh hain?
5. Works overdue hain? Escalations pending hain?

Har 🔴 finding bomb ledger me jata hai - auditor khud chup nahi baith sakta.
Report: state/auditor/YYYY-MM-DD.md
"""

import json
import os
import time

import config
import errorbox
import managers

AUDITOR_DIR = os.path.join(config.STATE_DIR, "auditor")
STATE_PATH = os.path.join(config.STATE_DIR, "state.json")

MANAGER_FRESH_SECONDS = 90 * 60
WATCHDOG_FRESH_SECONDS = 30 * 60
BOMB_FRESH_SECONDS = 35 * 60


def _load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError) as exc:
        errorbox.record_error(
            "auditor",
            f"state.json unreadable - overdue check skip: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state_store.save next run pe repair karega",
        )
        return {}


def _proc_age_seconds() -> float:
    try:
        with open("/proc/uptime", encoding="utf-8") as fh:
            uptime = float(fh.read().split()[0])
        with open("/proc/self/stat", encoding="utf-8") as fh:
            fields = fh.read().rsplit(")", 1)[1].split()
        hz = os.sysconf("SC_CLK_TCK")
        start_jiffies = float(fields[19])
        return max(0.0, uptime - start_jiffies / hz)
    except (OSError, ValueError, IndexError, AttributeError):
        return 0.0


def _age(path: str) -> float | None:
    try:
        return time.time() - os.path.getmtime(path)
    except OSError:
        return None


def _recent_duplicate(detail_prefix: str, window_s: int) -> bool:
    from datetime import datetime

    for e in errorbox.load_errors(400):
        if detail_prefix not in str(e.get("detail", "")):
            continue
        try:
            ts = datetime.fromisoformat(str(e.get("ts", "")).replace("Z", "+00:00")).timestamp()
        except (ValueError, TypeError):
            continue
        if time.time() - ts < window_s:
            return True
    return False


def _ledger_error_counts() -> dict:
    counts = {}
    for e in errorbox.load_errors(400):
        counts[e.get("work", "?")] = counts.get(e.get("work", "?"), 0) + 1
    return counts


def _ledger_error_counts_until(until_epoch: float | None) -> dict:
    counts = {}
    for e in errorbox.load_errors(400):
        if until_epoch is not None:
            try:
                if errorbox._parse_utc(e.get("ts", "")) > until_epoch - 1.0:
                    continue
            except Exception:
                pass
        counts[e.get("work", "?")] = counts.get(e.get("work", "?"), 0) + 1
    return counts


def _parse_report_count(path: str) -> int:
    try:
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("Errors (ledger):"):
                    return int(line.split(":")[1].split("|")[0].strip())
    except (OSError, ValueError, IndexError):
        pass
    return -1


def _pending_escalations() -> dict:
    pending = {}
    cutoff = time.strftime(
        "%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 24 * 3600)
    )
    try:
        for m in errorbox.load_messages(200):
            if m.get("type") in ("manager_escalate",) and m.get("ts", "") >= cutoff:
                work_key = m.get("work") or m.get("id") or "?"
                pending[work_key] = pending.get(work_key, 0) + 1
    except Exception as exc:
        errorbox.record_error(
            "auditor",
            f"escalation scan fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state/messages.jsonl check karo",
        )
    return pending


def _overdue_works(state: dict) -> list:
    try:
        import works

        last_run = state.get("last_run", {})
        now = time.time()
        out = []
        for w in works.CATALOG:
            interval = works.effective_interval(w) or 0
            if interval <= 0:
                continue
            last = last_run.get(w.name, 0)
            if not last:
                out.append(f"{w.name} (kabhi nahi)")
            elif now - last > interval * 1.5:
                out.append(f"{w.name} ({int((now - last) / 3600)}h)")
        return out
    except Exception as exc:
        errorbox.record_error(
            "auditor",
            f"overdue check fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="works.py import error dekho",
        )
        return []


def audit() -> dict:
    state = _load_state()
    findings = []
    manager_scores = {}

    pending_esc = _pending_escalations()

    catalog_works = []
    try:
        import works

        catalog_works = [w.name for w in works.CATALOG]
    except Exception as exc:
        errorbox.record_error(
            "auditor",
            f"works catalog unavailable - audit blind: {type(exc).__name__}: {str(exc)[:100]}",
            heal="works.py import error dekho",
        )
    if not catalog_works:
        findings.append(("🔴", "works catalog khali - kisi manager ko audit nahi kar paya"))

    for work in catalog_works:
        path = os.path.join(managers.MANAGERS_DIR, f"{work}.md")
        if not os.path.exists(path):
            manager_scores[work] = "🔴 missing"
            findings.append(("🔴", f"manager {work}: report file hi nahi - manager so raha hai"))
            errorbox.record_error(
                "auditor", f"manager {work} report missing - manager kaam nahi kar raha",
                heal="agle bot run pe managers.run_all() file bana dega",
            )
            continue
        age = _age(path)
        if age is None:
            manager_scores[work] = "🔴 missing"
            findings.append(
                ("🔴", f"manager {work}: report file missing (race) - agle cycle me dobara check hoga")
            )
            continue
        reported = _parse_report_count(path)
        try:
            report_mtime = os.path.getmtime(path)
        except OSError:
            report_mtime = None
        actual = _ledger_error_counts_until(report_mtime).get(work, 0)
        if reported < 0:
            manager_scores[work] = "🔴 corrupt"
            findings.append(
                ("🔴", f"manager {work}: report file corrupt/unparseable - padhi hi nahi ja rahi")
            )
            errorbox.record_error(
                "auditor", f"manager {work} report corrupt - 'Errors (ledger):' line missing",
                heal="agle bot run pe managers.run_all() file rewrite karega",
            )
            continue
        if age > MANAGER_FRESH_SECONDS:
            manager_scores[work] = "🔴 stale"
            findings.append(
                ("🔴", f"manager {work}: report {int(age / 60)} min purani - update nahi hui")
            )
            errorbox.record_error(
                "auditor", f"manager {work} report stale ({int(age / 60)} min)",
                heal="agle bot run pe refresh hoga - nahi hua to manager logic dekho",
            )
        elif reported >= 0 and reported < actual:
            manager_scores[work] = "⚠️ lazy"
            findings.append(
                ("⚠️", f"manager {work}: report me {reported} errors, ledger me {actual} - sab note nahi kiye")
            )
        else:
            manager_scores[work] = "🟢 ok"

    watchdog_file = os.path.join(config.STATE_DIR, "watchdog", time.strftime("%Y-%m-%d"))
    watchdog_path = watchdog_file + ".md"
    wd_age = _age(watchdog_path)
    proc_age = _proc_age_seconds()
    frozen_checkout = wd_age is not None and wd_age <= proc_age + 300
    if wd_age is None and not frozen_checkout:
        findings.append(
            ("🔴", "watchdog report file missing - watchdog cycle chala hi nahi (scheduler outage?)")
        )
        errorbox.record_error(
            "auditor", "watchdog report missing: file bani hi nahi",
            heal="watchdog cron (2,17,32,47) + GitHub Actions scheduler check karo",
        )
    elif wd_age is not None and not frozen_checkout and wd_age > WATCHDOG_FRESH_SECONDS:
        findings.append(
            ("🔴", f"watchdog report {int(wd_age / 60)} min purani - 15-min cycle miss ho raha hai")
        )
        if not _recent_duplicate("watchdog stale", 3600):
            errorbox.record_error(
                "auditor", f"watchdog stale: {int(wd_age / 60)} min",
                heal="watchdog cron (2,17,32,47) check karo",
            )

    try:
        import reminder as reminder_mod

        rem_age = _age(reminder_mod.result_path())
        if rem_age is None:
            findings.append(
                ("🔴", "reminder manager: scan file missing - scan kabhi chala hi nahi")
            )
            errorbox.record_error(
                "auditor", "reminder manager stale: result file missing",
                heal="bot run me reminder_mod.run_scan() chalna chahiye",
            )
        elif rem_age > MANAGER_FRESH_SECONDS:
            findings.append(
                ("🔴", f"reminder manager: scan {int(rem_age / 60)} min purana - kaam nahi kar raha")
            )
            errorbox.record_error(
                "auditor", f"reminder manager stale: {int(rem_age / 60)} min",
                heal="bot run me reminder_mod.run_scan() chalna chahiye",
            )
        pend_path = reminder_mod.PENDING_PATH
        if os.path.exists(pend_path):
            try:
                with open(pend_path, encoding="utf-8") as handle:
                    pend = json.load(handle)
                open_items = sum(1 for i in pend.get("items", []) if i.get("status") != "done")
                if open_items:
                    findings.append(("⚠️", f"pending manual kaam: {open_items} (/reminders se list)"))
            except (OSError, ValueError) as exc:
                errorbox.record_error(
                    "auditor",
                    f"pending_manual.json unreadable: {type(exc).__name__}: {str(exc)[:100]}",
                    heal="reminder scan next run pe rewrite karega",
                )
    except Exception as exc:
        errorbox.record_error(
            "auditor",
            f"reminder audit fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="reminder.py import error dekho",
        )

    try:
        import master as master_mod

        m_age = master_mod.last_master_age()
        if m_age is None:
            findings.append(
                ("🔴", "master report file missing - master cycle chala hi nahi (scheduler outage?)")
            )
            errorbox.record_error(
                "auditor", "master report missing: file bani hi nahi",
                heal="bot run me master_mod.run() chalna chahiye (30-min timer)",
            )
        elif m_age > 75 * 60:
            findings.append(
                ("🔴", f"master report {int(m_age / 60)} min purani - 30-min cycle miss ho raha hai")
            )
            errorbox.record_error(
                "auditor", f"master report stale: {int(m_age / 60)} min",
                heal="bot run me master_mod.run() chalna chahiye (30-min timer)",
            )
    except Exception as exc:
        errorbox.record_error(
            "auditor",
            f"master audit fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="master.py import error dekho",
        )

    for watcher_name, report_dir in (
        ("process audit manager", "audit_manager"),
        ("account error watcher", "account_watcher"),
        ("live peek manager", "live_manager"),
        ("suggestion manager", "suggestion_manager"),
        ("main audit umbrella", "main_audit"),
    ):
        try:
            watch_path = os.path.join(config.STATE_DIR, report_dir, time.strftime("%Y-%m-%d") + ".md")
            w_age = _age(watch_path)
            if w_age is None:
                findings.append(
                    ("🔴", f"{watcher_name}: report file missing - run ho hi nahi raha")
                )
                errorbox.record_error(
                    "auditor", f"{report_dir} stale: file bani hi nahi",
                    heal=f"bot run me {report_dir} run ho nahi raha - main.py wiring check karo",
                )
            elif w_age > MANAGER_FRESH_SECONDS:
                findings.append(
                    ("🔴", f"{watcher_name}: report {int(w_age / 60)} min purani - har bot run pe banni chahiye")
                )
                errorbox.record_error(
                    "auditor", f"{report_dir} stale: {int(w_age / 60)} min",
                    heal=f"bot run me {report_dir} run ho nahi raha - main.py wiring check karo",
                )
        except Exception as exc:
            errorbox.record_error(
                "auditor",
                f"{report_dir} audit fail: {type(exc).__name__}: {str(exc)[:100]}",
                heal=f"{report_dir} module import check karo",
            )

    bomb_path = os.path.join(config.STATE_DIR, "bombs", time.strftime("%Y-%m-%d") + ".md")
    bomb_age = _age(bomb_path)
    if bomb_age is None:
        findings.append(
            ("🔴", "bomb tracker file missing - rebuild nahi ho raha")
        )
        errorbox.record_error(
            "auditor", "bomb file missing: file bani hi nahi",
            heal="bot/watchdog dono rebuild karte hain - dono check karo",
        )
    elif bomb_age > BOMB_FRESH_SECONDS:
        findings.append(
            ("🔴", f"bomb tracker {int(bomb_age / 60)} min purani - rebuild nahi ho raha")
        )
        errorbox.record_error(
            "auditor", f"bomb file stale: {int(bomb_age / 60)} min",
            heal="bot/watchdog dono rebuild karte hain - dono check karo",
        )

    overdue = _overdue_works(state)
    if overdue:
        findings.append(("⚠️", f"overdue works: {', '.join(overdue[:6])}"))

    if pending_esc:
        esc_str = ", ".join(f"{w} x{n}" for w, n in sorted(pending_esc.items(), key=lambda kv: -kv[1])[:6])
        findings.append(("⚠️", f"escalations pending (human/manual): {esc_str}"))

    ok_count = sum(1 for s in manager_scores.values() if s == "🟢 ok")
    red_count = sum(1 for s in manager_scores.values() if s.startswith("🔴"))
    yellow_count = sum(1 for s in manager_scores.values() if s.startswith("⚠️"))

    try:
        os.makedirs(AUDITOR_DIR, exist_ok=True)
    except OSError:
        pass
    today = time.strftime("%Y-%m-%d", time.gmtime())
    ist = time.strftime("%H:%M", time.gmtime(time.time() + 5 * 3600 + 30 * 60))
    path = os.path.join(AUDITOR_DIR, f"{today}.md")
    lines = [
        f"# 🕵️ CHIEF AUDITOR — {today}",
        "",
        f"Updated: {ist} IST | Managers: {ok_count}🟢 {yellow_count}⚠️ {red_count}🔴",
        "",
    ]
    if findings:
        lines.append(f"## Findings ({len(findings)})")
        lines.append("")
        for level, text in findings:
            lines.append(f"- {level} {text}")
        lines.append("")
    else:
        lines.append("## Sab theek ✅ - sab managers apna kaam kar rahe hain")
        lines.append("")
    lines.append("## Manager scores")
    lines.append("")
    for work in sorted(manager_scores):
        lines.append(f"- {manager_scores[work]} {work}")
    lines.append("")
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    except OSError as exc:
        errorbox.record_error(
            "auditor",
            f"audit report write fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state/ writable hai? disk full check karo",
        )
        raise

    return {
        "path": path,
        "findings": findings,
        "ok": ok_count,
        "yellow": yellow_count,
        "red": red_count,
        "scores": manager_scores,
    }


def report_text() -> str:
    result = audit()
    try:
        with open(result["path"], encoding="utf-8") as handle:
            return handle.read()[:3900]
    except OSError as exc:
        errorbox.record_error(
            "auditor", f"report read fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle run pe dobara try hoga",
        )
        return ""


def telegram_text() -> str:
    result = audit()
    ist = time.strftime("%H:%M", time.gmtime(time.time() + 5 * 3600 + 30 * 60))
    lines = [f"🕵️ CHIEF AUDITOR — {ist} IST", ""]
    if result["findings"]:
        for level, text in result["findings"][:10]:
            lines.append(f"{level} {text}")
        if len(result["findings"]) > 10:
            lines.append(f"+{len(result['findings']) - 10} more (file me)")
    else:
        lines.append("✅ Sab managers apna kaam kar rahe hain - koi finding nahi")
    lines.append("")
    lines.append(
        f"Managers: {result['ok']}🟢 {result['yellow']}⚠️ {result['red']}🔴 | "
        f"Report: {result['path']}"
    )
    return "\n".join(lines)

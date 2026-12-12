import json
import os
import time

SEP = "━━━━━━━━━━━━━━━━━━━━"
CURSOR_PATH = os.path.join("state", "suggestion_manager", ".cursor.json")

FOCUS_TOPICS = (
    ("system_scan", "HEAD-TO-TOE SYSTEM SCAN"),
    ("market_update", "WORLD/MARKET RADAR"),
    ("tech_update", "DAILY TECH UPDATE - duniya ki nayi AI/tech/tools jo system ko better kar sakti hain"),
    ("customer_growth", "CUSTOMER GROWTH"),
    ("money_making", "HANDS-FREE MONEY MAKING"),
    ("bug_hunt", "BUG HUNT"),
    ("mistake_proof", "0% MISTAKE PROOFING"),
)


def _report_dir() -> str:
    import config

    return os.path.join(config.STATE_DIR, "suggestion_manager")


def _load_cursor() -> int:
    try:
        with open(CURSOR_PATH, encoding="utf-8") as handle:
            return int(json.load(handle).get("cursor", 0))
    except Exception:
        return 0


def _save_cursor(cursor: int) -> None:
    try:
        os.makedirs(os.path.dirname(CURSOR_PATH), exist_ok=True)
        with open(CURSOR_PATH, "w", encoding="utf-8") as handle:
            json.dump({"cursor": cursor}, handle)
    except Exception:
        pass


def _read_jsonl(path: str, limit: int = 500) -> list:
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.readlines()
        return [json.loads(line) for line in lines[-limit:] if line.strip()]
    except Exception:
        return []


def _system_snapshot(state: dict) -> str:
    import config

    today = time.strftime("%Y-%m-%d", time.gmtime())
    today_ts = today + "T"
    errors = [
        e
        for e in _read_jsonl(os.path.join("state", "errors.jsonl"))
        if str(e.get("ts", "")).startswith(today_ts)
    ]
    by_work = {}
    for e in errors:
        by_work[e.get("work", "?")] = by_work.get(e.get("work", "?"), 0) + 1
    events = [
        e
        for e in _read_jsonl(os.path.join("state", "events.jsonl"))
        if str(e.get("ts", "")).startswith(today_ts)
    ]
    by_event = {}
    for e in events:
        by_event[e.get("type", "?")] = by_event.get(e.get("type", "?"), 0) + 1
    today_state = state.get("today") or {}
    posted = today_state.get("posted") or {}
    failed = today_state.get("failed") or {}
    counts = today_state.get("counts") or {}
    manager_files = []
    for name in ("audit_manager", "account_watcher", "live_manager", "master"):
        path = os.path.join(config.STATE_DIR, name, today + ".md")
        try:
            if os.path.exists(path):
                manager_files.append(f"{name}: report BANI ({int((time.time() - os.path.getmtime(path)) / 60)} min purani)")
            else:
                manager_files.append(f"{name}: report NAHI bani")
        except OSError:
            manager_files.append(f"{name}: report check fail (file vanishing)")
    lines = [
        f"Aaj ke bombs/errors ({len(errors)} total): "
        + (", ".join(f"{w} x{n}" for w, n in sorted(by_work.items())) or "ZERO"),
        "Aaj ke events: " + (", ".join(f"{t} x{n}" for t, n in sorted(by_event.items())) or "none"),
        f"Aaj posted works: {len(posted)} | failed works: {len(failed)} | total ticks: {sum(counts.values())}",
        "Manager reports: " + " | ".join(manager_files),
    ]
    return "\n".join(lines)


def _topic_question(key: str, snapshot: str, market_brief: str) -> str:
    try:
        from llm import _VOTERS

        brains_count = len(_VOTERS)
    except Exception:
        brains_count = 21
    base = (
        f"Live system snapshot (aaj ka):\n{snapshot}\n\n"
        f"System: Telegram-governed earning machine, 21 works (blogs, devto, "
        f"hashnode, social posts, products), {brains_count} brains, har 30-min cycle, "
        "zero-approval auto-posting, bombs + managers ka network already hai. "
        "CORE RULE: sab kuch HANDS-FREE hona chahiye - jo suggestion manual "
        "kaam maange wo reject. Goal: 0% mistakes, hands-free, market me "
        "sabse aage.\n\n"
    )
    if key == "system_scan":
        return base + (
            "Head-to-toe scan karo: kaun sa system kahan fail/gir raha hai? "
            "Kaun sa manager/work kamzor hai? Kya better ho sakta hai? Har kona "
            "dekho - cadence, gates, audits, reminders. 3 sabse bade weaknesses "
            "+ har ek ka hands-free fix batao."
        )
    if key == "market_update":
        return base + (
            f"Live market/world radar (aaj ki news):\n{market_brief}\n\n"
            "Is news me kya hai jo humare 21 earning works ke liye faydemand ya "
            "khatarnak hai? Kya trend ka fayda hands-free uthana hai? Kya post "
            "angle change karna chahiye? 3 concrete moves batao."
        )
    if key == "customer_growth":
        return base + (
            "Customers/viewers/followers kaise aur aayein? Existing 21 works se "
            "zyada reach kaise mile - bina manual kaam ke, bina paisa kharch "
            "kiye? 3 concrete hands-free growth plays batao jo humare system me "
            "fit ho."
        )
    if key == "money_making":
        return base + (
            "21 works ke BAAD kya hands-free money-making add karein jo is "
            "system me fit ho (zero cost, ToS-safe, GitHub Actions pe chale, "
            "manual kaam ZERO)? 3 concrete ideas with pehla automatic step batao."
        )
    if key == "bug_hunt":
        return base + (
            "Aaj ke errors dekho: kaun sa work baar-baar fail ho raha hai? Root "
            "cause pattern kya hai? Kaun sa bug fix karne se sabse zyada smooth "
            "hoga? 3 concrete fixes priority order me batao."
        )
    return base + (
        "0% mistakes ka sapna hands-free tarike se kaise poora ho? Kya naya "
        "guard/check lagayein jo mistakes ko post hone se PEHLE pakde, bina "
        "kisi manual step ke? Kahan slip hone ka chance hai? 3 concrete "
        "hands-free guards batao."
    )


async def _market_brief() -> str:
    try:
        import radar

        return await radar.research_brief() or "(live news abhi available nahi)"
    except Exception as exc:
        return f"(radar fail: {type(exc).__name__})"


async def run_suggestions(state: dict) -> dict:
    import errorbox
    from llm import council, _VOTERS

    total_brains = len(_VOTERS)

    today = time.strftime("%Y-%m-%d", time.gmtime())
    out_dir = _report_dir()
    path = os.path.join(out_dir, f"{today}.md")
    cursor = _load_cursor()
    key, label = FOCUS_TOPICS[cursor % len(FOCUS_TOPICS)]
    _save_cursor(cursor + 1)

    snapshot = _system_snapshot(state)
    market_brief = await _market_brief() if key == "market_update" else ""
    question = _topic_question(key, snapshot, market_brief)
    verdict = await council(question)
    voices = verdict.get("answers") or {}
    if not voices:
        errorbox.record_error(
            "suggestion_manager",
            "sab brains empty - is round koi independent report nahi bani",
            heal="circuit breaker 5 min me auto-retry karega",
        )
        return {"path": "", "topic": key, "conclusion": ""}

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    old = ""
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as handle:
                old = handle.read()
        except OSError:
            old = ""
        if old.startswith("# 💡 SUGGESTION MANAGER"):
            old = old.split(SEP + "\n", 1)[-1] if SEP + "\n" in old else ""
    lines = [
        "# 💡 SUGGESTION MANAGER",
        "",
        f"Updated: {time.strftime('%H:%M', time.gmtime(time.time() + 19800))} IST | "
        f"Focus: {label} | Independent reports: {len(voices)}/{total_brains} | Round: {cursor + 1}",
        "",
        SEP,
        "",
        f"## 🧠 Har brain ki INDEPENDENT report - {label} (aapas me baat nahi hui)",
        "",
    ]
    for name, text in voices.items():
        lines.append(f"### {name}")
        lines.append("")
        lines.append(text[:900])
        lines.append("")
    lines.extend([SEP, "", "## System snapshot jo sab brains ko diya gaya", ""])
    lines.append(snapshot)
    lines.append("")
    if old.strip() and not old.startswith("# 💡"):
        lines.extend([SEP, "", old.rstrip()])
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    except OSError as exc:
        import errorbox

        errorbox.record_error(
            "suggestion_manager", f"report write fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle run pe dobara try hoga",
        )
    return {"path": path, "topic": key, "conclusion": "", "voices": len(voices)}

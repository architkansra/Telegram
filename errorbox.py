import json
import logging
import os
import time

STATE_DIR = os.path.join("state")
ERRORS_PATH = os.path.join(STATE_DIR, "errors.jsonl")
MESSAGES_PATH = os.path.join(STATE_DIR, "messages.jsonl")
MAX_LINES = 400

DIAGNOSES = [
    ("401", "auth token expired/invalid - token refresh ya re-auth chahiye"),
    ("403", "permission denied - bot ko admin/role chahiye"),
    ("429", "rate limit ya quota - agle run me auto-retry hoga"),
    ("key missing", "secret missing - GitHub secrets me add karo"),
    ("chat not found", "chat id/username galat hai ya user ne bot /start nahi kiya"),
    ("not a member", "bot ko channel admin banao (Post Messages ON)"),
    ("readtimeout", "network timeout - agle run me auto-retry hoga"),
    ("connecterror", "network unreachable - agle run me auto-retry hoga"),
    ("exceeded your current quota", "AI brain quota khatam - agli brain pe fallback ho gaya"),
    ("unsupported", "platform ne request reject ki - content format check karo"),
]


def _append(path: str, entry: dict) -> None:
    entry = dict(entry, ts=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
        _trim(path)
    except Exception as exc:
        logging.warning("errorbox append fail (%s): %s", path, exc)


def _trim(path: str) -> None:
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.readlines()
        if len(lines) > MAX_LINES:
            with open(path, "w", encoding="utf-8") as handle:
                handle.writelines(lines[-MAX_LINES:])
    except Exception:
        pass


def new_tracker() -> str:
    return time.strftime("%y%m%d-%H%M%S", time.gmtime())


def record_error(work: str, detail: str, heal: str = "") -> None:
    _append(ERRORS_PATH, {"type": "error", "work": work, "detail": str(detail)[:300], "heal": heal})
    logging.warning("errorbox[%s]: %s%s", work, str(detail)[:200], f" | heal: {heal}" if heal else "")


def record_message(tracker: str, target: str, title: str, ok: bool, detail: str = "") -> None:
    _append(
        MESSAGES_PATH,
        {
            "type": "message",
            "id": tracker,
            "target": str(target),
            "title": str(title)[:120],
            "ok": bool(ok),
            "detail": str(detail)[:200],
        },
    )


def record_event(kind: str, work: str, detail: str = "") -> None:
    _append(MESSAGES_PATH, {"type": kind, "id": work, "detail": str(detail)[:200]})


def load_messages(limit: int = 40) -> list:
    try:
        with open(MESSAGES_PATH, encoding="utf-8") as handle:
            lines = handle.readlines()
        return [json.loads(line) for line in lines[-limit:] if line.strip()]
    except Exception:
        return []


def missed_works(state: dict, agents: list) -> list:
    now = time.time()
    last_run = state.get("last_run", {})
    missed = []
    for agent in agents:
        interval = getattr(agent, "interval_seconds", 0) or 0
        if interval <= 0:
            continue
        last = last_run.get(agent.name, 0)
        if last and now - last > interval * 1.5:
            missed.append(f"{agent.name}: {int((now - last) / 3600)}h se pending (har {interval // 3600}h hona chahiye)")
        elif not last:
            missed.append(f"{agent.name}: kabhi chala hi nahi")
    return missed


def diagnose(result: str) -> list:
    text = (result or "").lower()
    return [fix for needle, fix in DIAGNOSES if needle in text]


def clear_x_token_cache() -> str:
    path = os.path.join(STATE_DIR, "x_oauth.json.enc")
    try:
        if os.path.exists(path):
            os.remove(path)
            return "stale X token cache cleared - fresh refresh next run"
    except Exception as exc:
        logging.warning("errorbox x-cache clear fail: %s", exc)
    return ""


def proactive_scan(state: dict, agents: list) -> None:
    now = time.time()
    last_run = state.get("last_run", {})
    for agent in agents:
        interval = getattr(agent, "interval_seconds", 0) or 0
        if interval <= 0:
            continue
        last = last_run.get(agent.name, 0)
        if last and now - last > interval * 2 + 3600:
            record_error(agent.name, f"overdue: {int((now - last) / 3600)}h se nahi chala (interval {interval}s)", heal="timer reset")
            last_run[agent.name] = 0
    state["last_run"] = last_run

    import config
    import works

    for work in works.CATALOG:
        for key in work.keys_required:
            if not getattr(config, key, ""):
                record_error("setup", f"missing key {key} for work {work.name}", heal="GitHub secrets me add karo")


def load_errors(limit: int = 30) -> list:
    try:
        with open(ERRORS_PATH, encoding="utf-8") as handle:
            lines = handle.readlines()
        return [json.loads(line) for line in lines[-limit:] if line.strip()]
    except Exception:
        return []

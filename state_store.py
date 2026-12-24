import json
import os
import time

import config


def path() -> str:
    return os.path.join(config.STATE_DIR, "state.json")


def load() -> dict:
    if os.path.exists(path()):
        try:
            with open(path(), "r", encoding="utf-8") as handle:
                data = json.load(handle)
            if isinstance(data, dict):
                return data
        except (json.JSONDecodeError, OSError) as exc:
            import time as time_mod

            import errorbox

            try:
                os.replace(path(), path() + f".corrupt-{int(time_mod.time())}")
            except OSError:
                pass
            errorbox.record_error(
                "state",
                f"state.json corrupt ({type(exc).__name__}) - backup + fresh start, timers reset",
                heal="backup state/*.corrupt me saved hai",
            )
    return {
        "update_offset": None,
        "chat_id": None,
        "pending": [],
        "last_run": {},
        "last_commit": None,
        "next_action": "Read CHECKPOINT.md pending section",
    }


def save(state: dict) -> None:
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        target = path()
        tmp = target + ".tmp"
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2)
        os.replace(tmp, target)
    except Exception as exc:
        import logging

        try:
            import errorbox

            errorbox.record_error("state_store", f"save fail: {type(exc).__name__}: {str(exc)[:120]}")
        except Exception:
            pass
        logging.warning("state save fail: %s", exc)


def max_update_offset(*values):
    offsets = []
    for value in values:
        try:
            if value is not None:
                offsets.append(int(value))
        except (TypeError, ValueError):
            continue
    return max(offsets) if offsets else None


def today_date() -> str:
    import time

    return time.strftime("%Y-%m-%d", time.gmtime())


def _fresh_today() -> dict:
    return {"date": today_date(), "counts": {}, "posted": {}, "failed": {}, "draft": {}, "last_link": {}}


def record_tick(work: str) -> None:
    state = load()
    today = state.get("today", {})
    if today.get("date") != today_date():
        today = _fresh_today()
    counts = today.setdefault("counts", {})
    counts[work] = counts.get(work, 0) + 1
    state["today"] = today
    save(state)


def record_result(work: str, status: str, link: str = "") -> None:
    state = load()
    today = state.get("today", {})
    if today.get("date") != today_date():
        today = _fresh_today()
    bucket = today.setdefault(status if status in ("posted", "failed", "draft") else "posted", {})
    bucket[work] = bucket.get(work, 0) + 1
    today.setdefault("last_result_ts", {})[work] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if link:
        today.setdefault("last_link", {})[work] = link
    state["today"] = today
    save(state)


def queue_resend(proposal_id: str) -> None:
    state = load()
    resend = state.setdefault("resend_cards", [])
    if proposal_id not in resend:
        resend.append(proposal_id)
        del resend[:-20]
    save(state)


def queue_repost(work: str) -> None:
    state = load()
    repost = state.setdefault("repost_queue", [])
    if work not in repost:
        repost.append(work)
    del repost[:-10]
    try:
        save(state)
    except OSError as exc:
        import errorbox

        errorbox.record_error("state", f"repost queue save fail: {type(exc).__name__}: {str(exc)[:100]}")


def consume_repost(work: str) -> bool:
    state = load()
    repost = state.get("repost_queue", [])
    if work not in repost:
        return False
    try:
        repost.remove(work)
        save(state)
    except OSError:
        return False
    return True


def set_key_expiry(key: str, exp_ts: float) -> None:
    state = load()
    expiry = state.setdefault("key_expiry", {})
    expiry[key] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(exp_ts))
    try:
        save(state)
    except OSError as exc:
        import errorbox

        errorbox.record_error("state", f"key expiry save fail: {type(exc).__name__}: {str(exc)[:100]}")

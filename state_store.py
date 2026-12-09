import json
import os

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
    os.makedirs(config.STATE_DIR, exist_ok=True)
    with open(path(), "w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2)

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
        except (json.JSONDecodeError, OSError):
            pass
    return {"update_offset": None, "chat_id": None, "pending": []}


def save(state: dict) -> None:
    os.makedirs(config.STATE_DIR, exist_ok=True)
    with open(path(), "w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2)

import json
import os

import config


class Settings:
    def __init__(self) -> None:
        self.path = os.path.join(config.STATE_DIR, "overrides.json")
        self.overrides: dict = {}
        self._load()

    def _load(self) -> None:
        if os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as handle:
                    self.overrides = json.load(handle)
            except (json.JSONDecodeError, OSError):
                self.overrides = {}

    def get(self, job: str, key: str):
        return self.overrides.get(job, {}).get(key)

    def set(self, job: str, key: str, value) -> None:
        self.overrides.setdefault(job, {})[key] = value
        self._save()

    def _save(self) -> None:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump(self.overrides, handle, indent=2)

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
            except (json.JSONDecodeError, OSError) as exc:
                self.overrides = {}
                try:
                    import errorbox

                    errorbox.record_error(
                        "settings",
                        f"overrides.json unreadable - pace fixes lost: {type(exc).__name__}: {str(exc)[:100]}",
                        heal="file corrupt hai - managers pace fix dobara likh denge",
                    )
                except Exception:
                    pass

    def get(self, job: str, key: str):
        return self.overrides.get(job, {}).get(key)

    def set(self, job: str, key: str, value) -> None:
        self.overrides.setdefault(job, {})[key] = value
        self._save()

    def _save(self) -> None:
        try:
            os.makedirs(config.STATE_DIR, exist_ok=True)
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as handle:
                json.dump(self.overrides, handle, indent=2)
            os.replace(tmp, self.path)
        except OSError as exc:
            try:
                import errorbox

                errorbox.record_error(
                    "settings",
                    f"overrides.json save fail - pace fixes lost: {type(exc).__name__}: {str(exc)[:100]}",
                    heal="agle cycle me pace fix dobara likhega",
                )
            except Exception:
                pass

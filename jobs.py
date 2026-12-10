import yaml


_last_good: dict = {}


def load_jobs(path: str) -> dict:
    global _last_good
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle) or {}
        _last_good = data
        return data
    except Exception as exc:
        try:
            import errorbox

            errorbox.record_error(
                "jobs",
                f"jobs file load fail ({path}): {type(exc).__name__}: {str(exc)[:100]}",
                heal="jobs.yml corrupt - last-good config se chal rahe hain; file theek karo",
            )
        except Exception:
            pass
        return _last_good

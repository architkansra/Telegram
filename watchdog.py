import json
import subprocess
import sys
import time

BRANCH = sys.argv[1] if len(sys.argv) > 1 else "main"
STALE_SECONDS = 7200


def heartbeat_age() -> float:
    try:
        with open("state/state.json", encoding="utf-8") as handle:
            state = json.load(handle)
        hb = state.get("heartbeat", 0)
        if not hb:
            return 1e12
        return max(0.0, time.time() - float(hb))
    except (OSError, ValueError):
        return 1e12


def record_error(detail: str) -> None:
    import errorbox

    errorbox.record_error("watchdog", detail, heal="bot run khud dispatch kar diya - resurrect ho gaya")


def resurrect() -> bool:
    proc = subprocess.run(
        ["gh", "workflow", "run", "bot.yml", "--ref", BRANCH],
        capture_output=True,
        text=True,
        timeout=60,
        env={**__import__("os").environ, "GH_TOKEN": __import__("os").environ.get("GITHUB_TOKEN", "")},
    )
    print("dispatch:", proc.returncode, (proc.stderr or proc.stdout).strip()[:200])
    return proc.returncode == 0


def commit_error() -> None:
    subprocess.run(["git", "add", "state/errors.jsonl"], capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", "watchdog: bot dead - resurrect dispatched"],
        capture_output=True,
    )
    subprocess.run(["git", "push"], capture_output=True, timeout=120)


def main() -> int:
    age = heartbeat_age()
    if age <= STALE_SECONDS:
        print(f"bot alive (heartbeat {int(age / 60)} min old) - kuch nahi karna")
        return 0
    hours = int(age // 3600)
    record_error(f"bot {hours}h+ se DEAD (heartbeat stale) - schedule skip hua ya run fail hua")
    commit_error()
    ok = resurrect()
    print("WATCHDOG: bot resurrect", "OK" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

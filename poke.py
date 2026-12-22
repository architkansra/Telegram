"""Poke guard: inactive workflows ko age-based schedule se start karo.

External cron (cron-job.org) har 1 min me poke.yml dispatch karta hai.
Poke bot, fill, aur post ke latest runs check karta hai:
- kisi bhi workflow ka active/queued run ho to dispatch skip
- koi run na ho to dispatch
- latest run ke complete hone ke baad cooldown tak dispatch skip
GitHub API unknown ho to dispatch skip, duplicate runs nahi banate.
"""
import datetime as dt
import json
import os
import subprocess
import sys

REPO = os.environ.get("GITHUB_REPO", "architkansra/Telegram")
REF = os.environ.get("GITHUB_REF_NAME", "vibe/telegram-earning-bot-3c4ce3")
ACTIVE_STATES = {"in_progress", "queued", "waiting", "pending"}
DEFAULT_COOLDOWNS = {
    "bot": 30 * 60,
    "fill": 20 * 60,
    "post": 10 * 60,
}


def _gh(args: list) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["gh"] + args,
        capture_output=True,
        text=True,
        timeout=60,
        env={**os.environ, "GH_TOKEN": os.environ.get("GH_TOKEN", "")},
    )


def _workflow_runs(workflow: str) -> list[dict]:
    proc = _gh([
        "api",
        f"repos/{REPO}/actions/workflows/{workflow}.yml/runs?per_page=10",
    ])
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout).strip()[:150])
    return json.loads(proc.stdout).get("workflow_runs", [])


def _cooldown(workflow: str) -> float:
    return float(os.environ.get(f"{workflow.upper()}_POKE_COOLDOWN_S", DEFAULT_COOLDOWNS[workflow]))


def _needs_poke(workflow: str) -> bool | None:
    try:
        runs = _workflow_runs(workflow)
        if any(run.get("status") in ACTIVE_STATES for run in runs):
            return False
        if not runs:
            return True
        latest = runs[0]
        stamp = latest.get("updated_at") or latest.get("created_at") or ""
        completed = dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        if completed.tzinfo is None:
            completed = completed.replace(tzinfo=dt.timezone.utc)
        age = dt.datetime.now(dt.timezone.utc) - completed
        return age.total_seconds() >= _cooldown(workflow)
    except Exception as exc:
        print(f"{workflow} check fail: {type(exc).__name__}: {str(exc)[:120]} - dispatch skip")
        return None


def bot_active() -> bool | None:
    try:
        return any(run.get("status") in ACTIVE_STATES for run in _workflow_runs("bot"))
    except Exception as exc:
        print(f"bot_active fail: {type(exc).__name__}: {str(exc)[:120]} - dispatch skip")
        return None


def bot_needs_poke() -> bool | None:
    return _needs_poke("bot")


def fill_needs_poke() -> bool | None:
    return _needs_poke("fill")


def post_needs_poke() -> bool | None:
    return _needs_poke("post")


def _dispatch(workflow: str) -> bool:
    try:
        proc = _gh(["workflow", "run", f"{workflow}.yml", "--repo", REPO, "--ref", REF])
    except Exception as exc:
        print(f"{workflow} dispatch fail: {type(exc).__name__}: {str(exc)[:120]}")
        return False
    if proc.returncode != 0:
        print(f"{workflow} dispatch fail:", (proc.stderr or proc.stdout).strip()[:200])
        return False
    return True


def dispatch_bot() -> bool:
    return _dispatch("bot")


def dispatch_fill() -> bool:
    return _dispatch("fill")


def dispatch_post() -> bool:
    return _dispatch("post")


def main() -> int:
    code = 0
    for name, needs_poke, dispatch in (
        ("bot", bot_needs_poke, dispatch_bot),
        ("fill", fill_needs_poke, dispatch_fill),
        ("post", post_needs_poke, dispatch_post),
    ):
        try:
            needed = needs_poke()
            if needed is None:
                print(f"{name} status unknown - poke skip")
                code = 1
            elif needed:
                ok = dispatch()
                print(f"{name} DISPATCHED - poke done" if ok else f"{name} poke fail")
                if not ok:
                    code = 1
            else:
                print(f"{name} fresh hai - poke skip")
        except Exception as exc:
            print(f"{name} poke fail: {type(exc).__name__}: {str(exc)[:150]} - dispatch skip")
            code = 1
    return code


if __name__ == "__main__":
    sys.exit(main())

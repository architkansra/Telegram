"""Poke guard: bot off hai to turant start karo.

External cron (cron-job.org) har 1 min me poke.yml dispatch karta hai
(PAT header ke saath). poke.yml ye script chalata hai:
- bot run active (in_progress/queued) hai => kuch nahi karo
- bot off hai => bot.yml dispatch (GITHUB_TOKEN se - workflow_dispatch
  GITHUB_TOKEN ke saath allowed hai, recursion-safe)
GitHub ka apna scheduler bhi backup hai (poke.yml cron * * * * *).
"""
import json
import os
import subprocess
import sys

REPO = os.environ.get("GITHUB_REPO", "architkansra/Telegram")
REF = os.environ.get("GITHUB_REF_NAME", "vibe/telegram-earning-bot-3c4ce3")
ACTIVE_STATES = {"in_progress", "queued", "waiting", "pending"}


def _gh(args: list) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["gh"] + args,
        capture_output=True,
        text=True,
        timeout=60,
        env={**os.environ, "GH_TOKEN": os.environ.get("GH_TOKEN", "")},
    )


def bot_active() -> bool:
    try:
        return _bot_active_inner()
    except Exception as exc:
        print(f"bot_active fail: {type(exc).__name__}: {str(exc)[:120]} - safe-side start karunga")
        return False


def _bot_active_inner() -> bool:
    try:
        proc = _gh([
            "api",
            f"repos/{REPO}/actions/workflows/bot.yml/runs?per_page=3",
        ])
    except Exception as exc:
        print(f"run-list fail: {type(exc).__name__}: {str(exc)[:120]} - safe-side se bot start karunga")
        return False
    if proc.returncode != 0:
        print("run-list fail, safe-side se bot start karunga:", proc.stderr[:150])
        return False
    runs = json.loads(proc.stdout).get("workflow_runs", [])
    return any(r.get("status") in ACTIVE_STATES for r in runs)


def dispatch_bot() -> bool:
    try:
        proc = _gh(["workflow", "run", "bot.yml", "--repo", REPO, "--ref", REF])
    except Exception as exc:
        print(f"dispatch_bot fail: {type(exc).__name__}: {str(exc)[:120]}")
        return False
    if proc.returncode != 0:
        print("dispatch fail:", (proc.stderr or proc.stdout).strip()[:200])
        return False
    return True


def fill_needs_poke() -> bool:
    """R238 fix: fill engine (fill.yml) ka GitHub scheduler kabhi fire hi nahi
    hua (fork = schedules disabled, sab kuch external cron se hai). Poke ab
    fill ka last-run age check karke khud dispatch karega - ToS-safe pattern
    (fill 12-min cap, concurrency fill, cancel-in-progress false)."""
    try:
        proc = _gh([
            "api",
            f"repos/{REPO}/actions/workflows/fill.yml/runs?per_page=1",
        ])
        if proc.returncode != 0:
            print("fill run-list fail, safe-side dispatch try karunga")
            return True
        runs = json.loads(proc.stdout).get("workflow_runs", [])
        if not runs:
            return True
        run = runs[0]
        if run.get("status") in ACTIVE_STATES:
            return False
        import datetime as dt

        created = dt.datetime.fromisoformat(
            run.get("created_at", "").replace("Z", "+00:00")
        )
        age = dt.datetime.now(dt.timezone.utc) - created
        return age.total_seconds() > 20 * 60
    except Exception as exc:
        print(f"fill check fail: {type(exc).__name__}: {str(exc)[:120]} - skip")
        return False


def dispatch_fill() -> bool:
    try:
        proc = _gh(["workflow", "run", "fill.yml", "--repo", REPO, "--ref", REF])
    except Exception as exc:
        print(f"dispatch_fill fail: {type(exc).__name__}: {str(exc)[:120]}")
        return False
    if proc.returncode != 0:
        print("fill dispatch fail:", (proc.stderr or proc.stdout).strip()[:200])
        return False
    return True


def watchdog_needs_poke() -> bool:
    try:
        proc = _gh([
            "api",
            f"repos/{REPO}/actions/workflows/watchdog.yml/runs?per_page=1",
        ])
        if proc.returncode != 0:
            print("watchdog run-list fail, safe-side skip:", proc.stderr[:120])
            return False
        runs = json.loads(proc.stdout).get("workflow_runs", [])
        if not runs:
            return True
        run = runs[0]
        if run.get("status") in ACTIVE_STATES:
            return False
        import datetime as dt

        created = dt.datetime.fromisoformat(
            run.get("created_at", "").replace("Z", "+00:00")
        )
        age = dt.datetime.now(dt.timezone.utc) - created
        return age.total_seconds() > 25 * 60
    except Exception as exc:
        print(f"watchdog check fail: {type(exc).__name__}: {str(exc)[:120]} - skip")
        return False


def dispatch_watchdog() -> bool:
    try:
        proc = _gh(["workflow", "run", "watchdog.yml", "--repo", REPO, "--ref", REF])
    except Exception as exc:
        print(f"dispatch_watchdog fail: {type(exc).__name__}: {str(exc)[:120]}")
        return False
    if proc.returncode != 0:
        print("watchdog dispatch fail:", (proc.stderr or proc.stdout).strip()[:200])
        return False
    return True


def main() -> int:
    code = 0
    try:
        if bot_active():
            print("bot chal raha hai - poke skip")
        else:
            ok = dispatch_bot()
            print("bot DISPATCHED - poke done" if ok else "poke fail")
            code = 0 if ok else 1
    except Exception as exc:
        print(f"check fail: {type(exc).__name__}: {str(exc)[:150]} - skip (bomb-safe: galat poke se double-run)")
        code = 1
    try:
        if watchdog_needs_poke():
            ok = dispatch_watchdog()
            print("watchdog DISPATCHED - poke done" if ok else "watchdog poke fail")
            if not ok:
                code = 1
        else:
            print("watchdog fresh hai - poke skip")
    except Exception as exc:
        print(f"watchdog poke fail: {type(exc).__name__}: {str(exc)[:150]} - bomb-safe skip")
        code = 1
    try:
        if fill_needs_poke():
            ok = dispatch_fill()
            print("fill DISPATCHED - poke done" if ok else "fill poke fail")
            if not ok:
                code = 1
        else:
            print("fill fresh hai - poke skip")
    except Exception as exc:
        print(f"fill poke fail: {type(exc).__name__}: {str(exc)[:150]} - bomb-safe skip")
        code = 1
    return code


if __name__ == "__main__":
    sys.exit(main())

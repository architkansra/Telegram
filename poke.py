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
    proc = _gh([
        "api",
        f"repos/{REPO}/actions/workflows/bot.yml/runs?per_page=3",
    ])
    if proc.returncode != 0:
        print("run-list fail, safe-side se bot start karunga:", proc.stderr[:150])
        return False
    runs = json.loads(proc.stdout).get("workflow_runs", [])
    return any(r.get("status") in ACTIVE_STATES for r in runs)


def dispatch_bot() -> bool:
    proc = _gh(["workflow", "run", "bot.yml", "--repo", REPO, "--ref", REF])
    if proc.returncode != 0:
        print("dispatch fail:", (proc.stderr or proc.stdout).strip()[:200])
        return False
    return True


def main() -> int:
    try:
        if bot_active():
            print("bot chal raha hai - poke skip")
            return 0
    except Exception as exc:
        print(f"check fail: {type(exc).__name__}: {str(exc)[:150]} - skip (bomb-safe: galat poke se double-run)")
        return 1
    ok = dispatch_bot()
    print("bot DISPATCHED - poke done" if ok else "poke fail")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

"""R240 NEVER-STOP POSTER — micro-run: sirf POSTING, generation NAHI.

User full-authority redesign: posting ko 55-min bot monolith se AZAD kiya.
Ye chhota run (8-min cap) har 10 min chalega:
  - queue se post, queue khali to BANK se post (har din)
  - generation YAHAN NAHI hoti (monkey-patched off) — wo fill.yml ka kaam hai
  - har tick ke baad state commit+push (crash = zero loss)
  - run mare to agla post-run 10 min me (self-chain + cron)
Posting ab generation ki bimari se kabhi infect nahi ho sakta.
"""

import asyncio
import json
import os
import time

POST_MAX_TICKS = int(os.getenv("POST_MAX_TICKS", "6"))


def _git_sync(reason: str) -> None:
    """Har tick ke baad turant commit+push (warmup._autocommit jaisa)."""
    import subprocess

    try:
        import state_guard

        state_guard.scrub_all()
        subprocess.run(["git", "add", "state/", "bank/"], check=False, capture_output=True, timeout=30)
        r = subprocess.run(
            ["git", "commit", "-m", f"poster autocommit: {reason}"],
            check=False, capture_output=True, timeout=30,
        )
        if r.returncode == 0:
            for _ in range(3):
                p = subprocess.run(["git", "push", "origin", "HEAD"], check=False, capture_output=True, timeout=60)
                if p.returncode == 0:
                    break
                subprocess.run(
                    ["git", "pull", "--rebase", "--autostash", "origin", "main"],
                    check=False, capture_output=True, timeout=60,
                )
    except Exception:
        pass


async def main() -> None:
    import errorbox
    import executors
    import state_store
    import works

    # telegram DM/channel posts ke liye lightweight bot (no polling)
    if os.getenv("TELEGRAM_BOT_TOKEN"):
        try:
            from telegram import Bot

            executors.set_bot(lambda: Bot(os.environ["TELEGRAM_BOT_TOKEN"]))
        except Exception as exc:
            errorbox.record_error("poster", f"bot init fail: {type(exc).__name__}: {str(exc)[:100]}")

    queue = approvals_queue()
    agents = works.build_work_agents(queue, _notifier)
    for agent in agents:
        ex = getattr(agent, "work_executor", None)
        if ex:
            queue.register_executor(agent.name, ex)

    # GENERATION OFF — poster sirf post karta hai (queue/bank se); fill generate karta hai
    async def _no_produce(*_a, **_k):
        return []

    for agent in agents:
        agent._produce = _no_produce
        if hasattr(agent, "_produce_with_bridge"):
            agent._produce_with_bridge = _no_produce

    state = state_store.load()
    last_run = state.get("last_run", {})
    now = time.time()
    ticks = 0
    for agent in sorted(
        agents,
        key=lambda a: (now - last_run.get(a.name, 0)) - a.interval_seconds,
        reverse=True,
    ):
        if ticks >= POST_MAX_TICKS:
            break
        if now - last_run.get(agent.name, 0) < agent.interval_seconds:
            continue
        try:
            await agent.tick()
            last_run[agent.name] = now
            state_store.record_tick(agent.name)
            errorbox.record_event("poster_tick", agent.name, f"poster tick {ticks + 1}/{POST_MAX_TICKS}")
        except Exception as exc:
            errorbox.record_error(
                agent.name,
                f"poster tick fail: {type(exc).__name__}: {str(exc)[:150]}",
                heal="agle poster run me auto-retry",
            )
        ticks += 1
        state["last_run"] = last_run
        state_store.save(state)
        _git_sync(f"{agent.name} tick")
    try:
        import alarm as alarm_mod

        await alarm_mod.tick(bot=executors._bot())
    except Exception:
        pass
    try:
        import posting_schedule

        await posting_schedule.tick(bot=executors._bot())
    except Exception:
        pass


def approvals_queue():
    import approvals

    return approvals.ApprovalQueue()


async def _notifier(proposal) -> None:
    """Approval-need wale proposals ka DM bot run me hota hai; poster sirf log karta hai."""
    import errorbox

    errorbox.record_event("approval_needed", proposal.job, f"poster: {proposal.title[:80]}")


if __name__ == "__main__":
    asyncio.run(main())

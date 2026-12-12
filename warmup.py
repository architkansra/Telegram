import asyncio
import os
import time

BUDGET = int(os.getenv("WARMUP_BUDGET", "40"))
SLEEP_S = float(os.getenv("WARMUP_SLEEP", "2"))
BANK_CAP = 4


def _bank_count(work_name: str) -> int:
    import content_bank

    try:
        prefix = f"{work_name}__"
        return len(
            [
                f
                for f in os.listdir(content_bank.BANK_DIR)
                if f.startswith(prefix) and f.endswith(".md")
            ]
        )
    except OSError:
        return 0


async def run_warmup(budget: int = BUDGET) -> dict:
    import errorbox
    import state_store
    import works

    summary = {"queue_posts": 0, "bank_posts": 0, "spent": 0, "works_skipped": []}
    for work in works.CATALOG:
        if summary["spent"] >= budget:
            break
        if work.name == "teepublic" or work.kind not in works.PUBLIC_KINDS:
            continue
        agent = works.GenericWorkAgent(None, None, work)
        queue_len = len(agent._queue(state_store.load()))
        while queue_len < works.READY_QUEUE_MAX and summary["spent"] < budget:
            extra = await agent._produce(bake=True)
            if not extra:
                summary["works_skipped"].append(work.name)
                break
            agent._bake_next(extra)
            summary["spent"] += 1
            queue_len = len(agent._queue(state_store.load()))
            await asyncio.sleep(SLEEP_S)
        bank_count = _bank_count(work.name)
        for _ in range(BANK_CAP * 2):
            if bank_count >= BANK_CAP or summary["spent"] >= budget:
                break
            ok = await agent._bake_evergreen()
            summary["spent"] += 1
            if not ok:
                break
            bank_count = _bank_count(work.name)
            await asyncio.sleep(SLEEP_S)
        summary["queue_posts"] += queue_len
        summary["bank_posts"] += bank_count
    state = state_store.load()
    state["warmup"] = {
        "last_run": time.strftime("%Y-%m-%d %H:%M"),
        "spent": summary["spent"],
        "queue_posts": summary["queue_posts"],
        "bank_posts": summary["bank_posts"],
    }
    state_store.save(state)
    errorbox.record_event(
        "warmup",
        "system",
        f"top-up done: spent {summary['spent']}/{budget}, queue total {summary['queue_posts']}, bank total {summary['bank_posts']}",
    )
    return summary


def main() -> None:
    try:
        summary = asyncio.run(run_warmup())
        print(f"warmup done: {summary}")
    except Exception as exc:
        import errorbox

        errorbox.record_error("warmup", f"{type(exc).__name__}: {str(exc)[:120]}")
        print(f"warmup fail: {type(exc).__name__} - agli cycle dobara try karega")


if __name__ == "__main__":
    main()

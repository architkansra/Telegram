import asyncio
import os
import time

BUDGET = int(os.getenv("WARMUP_BUDGET", "40"))
SLEEP_S = float(os.getenv("WARMUP_SLEEP", "2"))
BANK_CAP = 4
PAUSE_FILL_MINUTES = float(os.getenv("PAUSE_FILL_MINUTES", "14"))
FILL_MAX_MINUTES = float(os.getenv("WARMUP_MAX_MINUTES", "10"))  # R241: 55-min killer fix - non-paused warmup cap
CALL_TIMEOUT_S = float(os.getenv("WARMUP_CALL_TIMEOUT", "240"))
AUTOCOMMIT = os.getenv("WARMUP_AUTOCOMMIT", "1") != "0"


def _autocommit(reason: str) -> None:
    if not AUTOCOMMIT:
        return
    try:
        import config
        import errorbox
        import state_guard

        branch = getattr(config, "GITHUB_BRANCH", "vibe/telegram-earning-bot-3c4ce3")
        result = state_guard.sync(branch, ("state/", "bank/"), f"warmup autocommit: {reason}")
        if result:
            errorbox.record_error(
                "state_sync",
                f"warmup sync failed: {reason}",
                heal="manual rebase resolution zaroori",
            )
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "state_sync",
            f"warmup sync exception: {type(exc).__name__}: {str(exc)[:120]}",
            heal="agli run me retry",
        )




def _remaining_timeout(deadline: float) -> float:
    remaining = deadline - time.time()
    if remaining <= 0:
        return 0.0
    return min(CALL_TIMEOUT_S, remaining)


def _bank_count(work_name: str) -> int:
    import content_bank
    import state_store

    return _fresh_bank_count(work_name, state_store.load())


async def run_warmup(budget: int = BUDGET) -> dict:
    import errorbox
    import state_store
    import works

    state = state_store.load()
    paused = bool(state.get("posting_pause"))
    effective_budget = 10**9 if paused else budget
    # R241: deadline AB HAMESHA - non-paused warmup bhi FILL_MAX_MINUTES me ruke,
    # warna 80-call pass ~53min kha jata hai aur bot.yml ka MAIN CYCLE (posting) kabhi nahi chalta
    deadline = time.time() + (PAUSE_FILL_MINUTES if paused else FILL_MAX_MINUTES) * 60
    summary = {"queue_posts": 0, "bank_posts": 0, "spent": 0, "works_skipped": []}
    while True:
        spent_before_pass = summary["spent"]
        for work in works.CATALOG:
            if summary["spent"] >= effective_budget:
                break
            if deadline and time.time() > deadline:
                break
            if work.name == "teepublic" or work.kind not in works.PUBLIC_KINDS:
                continue
            agent = works.GenericWorkAgent(None, None, work)
            queue_len = len(agent._queue(state_store.load()))
            while queue_len < works.READY_QUEUE_MAX and summary["spent"] < effective_budget:
                if deadline and time.time() > deadline:
                    break
                timeout = _remaining_timeout(deadline)
                if timeout <= 0:
                    break
                try:
                    extra = await asyncio.wait_for(agent._produce(bake=True), timeout=timeout)
                except asyncio.TimeoutError:
                    summary["works_skipped"].append(f"{work.name}:produce-timeout")
                    break
                if not extra:
                    summary["works_skipped"].append(work.name)
                    break
                agent._bake_next(extra)
                summary["spent"] += 1
                _autocommit(f"{work.name} queue+1 (spent {summary['spent']})")
                queue_len = len(agent._queue(state_store.load()))
                await asyncio.sleep(SLEEP_S)
            bank_count = _bank_count(work.name)
            for _ in range(BANK_CAP * 2):
                if bank_count >= BANK_CAP or summary["spent"] >= effective_budget:
                    break
                if deadline and time.time() > deadline:
                    break
                timeout = _remaining_timeout(deadline)
                if timeout <= 0:
                    break
                try:
                    ok = await asyncio.wait_for(agent._bake_evergreen(), timeout=timeout)
                except asyncio.TimeoutError:
                    summary["works_skipped"].append(f"{work.name}:bake-timeout")
                    break
                summary["spent"] += 1
                if ok:
                    _autocommit(f"{work.name} bank+1 (spent {summary['spent']})")
                if not ok:
                    break
                bank_count = _bank_count(work.name)
                await asyncio.sleep(SLEEP_S)
            summary["queue_posts"] += queue_len
            summary["bank_posts"] += bank_count
        if not paused:
            break
        if deadline and time.time() > deadline:
            break
        if _all_full(state_store.load()):
            break
        if summary["spent"] == spent_before_pass:
            break
    state = state_store.load()
    state["warmup"] = {
        "last_run": time.strftime("%Y-%m-%d %H:%M"),
        "spent": summary["spent"],
        "queue_posts": summary["queue_posts"],
        "bank_posts": summary["bank_posts"],
    }
    _pause_check(state)
    state_store.save(state)
    errorbox.record_event(
        "warmup",
        "system",
        f"top-up done: spent {summary['spent']}/{budget}{' (pause fill)' if paused else ''}, queue total {summary['queue_posts']}, bank total {summary['bank_posts']}",
    )
    return summary


def _all_full(state: dict) -> bool:
    import works

    for work in _eligible(state):
        agent = works.GenericWorkAgent(None, None, work)
        if len(agent._queue(state)) < works.READY_QUEUE_MAX:
            return False
        if _fresh_bank_count(work.name, state) < BANK_CAP:
            return False
    return True


def _eligible(state: dict) -> list:
    import works

    return [
        w for w in works.CATALOG
        if w.name != "teepublic" and w.kind in works.PUBLIC_KINDS
    ]


def _fresh_bank_count(work_name: str, state: dict) -> int:
    import content_bank

    used = set((state.get("content_bank_used") or {}).get(work_name) or [])
    try:
        prefix = f"{work_name}__"
        return len(
            [
                f
                for f in os.listdir(content_bank.BANK_DIR)
                if f.startswith(prefix) and f.endswith(".md") and f[len(prefix):-3] not in used
            ]
        )
    except OSError:
        return 0


def _pause_check(state: dict) -> None:
    import errorbox

    # R239-REMEDY (user order): pause system PERMANENTLY retired - kaam kabhi nahi rukega
    if state.get("posting_pause") or not state.get("initial_fill_done"):
        state["posting_pause"] = False
        state["initial_fill_done"] = True
        errorbox.record_event(
            "pause_retired",
            "system",
            "R239-REMEDY: pause system permanently retired - posting + fill dono hamesha chalenge",
        )
    if state.get("initial_fill_done"):
        if state.get("posting_pause"):
            state["posting_pause"] = False
            errorbox.record_event(
                "pause_retired",
                "system",
                "one-time initial fill pause retire ho chuka - posting kabhi pause nahi hoga",
            )
        return
    if not state.get("posting_pause"):
        return
    import works

    eligible = _eligible(state)
    total = len(eligible)
    queue_ok = sum(
        1 for w in eligible
        if len(works.GenericWorkAgent(None, None, w)._queue(state)) >= works.READY_QUEUE_MAX
    )
    bank_ok = sum(1 for w in eligible if _fresh_bank_count(w.name, state) >= BANK_CAP)
    if queue_ok >= total and bank_ok >= total:
        state["posting_pause"] = False
        state["initial_fill_done"] = True
        errorbox.record_event(
            "posting_resume",
            "system",
            f"QUEUE AUR BANK FULL - queue {queue_ok}/{total}, bank fresh {bank_ok}/{total}, sab gates pass - posting resume",
        )
    else:
        errorbox.record_event(
            "posting_pause_fill",
            "system",
            f"posting pause - fill chal raha hai: queue {queue_ok}/{total} works full, bank fresh {bank_ok}/{total} works full",
        )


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

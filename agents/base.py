import asyncio
import logging
import uuid

from approvals import ApprovalQueue, Proposal


class BaseAgent:
    name = "base"

    def __init__(self, queue: ApprovalQueue, notifier, interval_seconds: int) -> None:
        self.queue = queue
        self.notifier = notifier
        self.interval_seconds = interval_seconds

    async def start(self) -> None:
        logging.info("agent %s started (interval %ss)", self.name, self.interval_seconds)
        while True:
            try:
                await self.tick()
            except Exception:
                logging.exception("agent %s tick failed", self.name)
            await asyncio.sleep(self.interval_seconds)

    async def tick(self) -> None:
        for proposal in await self.propose():
            proposal.id = f"{self.name}-{uuid.uuid4().hex[:8]}"
            if proposal.requires_approval:
                await self.queue.submit(proposal)
                await self.notifier(proposal)
                continue
            result = await self.queue.auto_execute(proposal)
            report = Proposal(
                id=f"{proposal.id}-auto",
                job=proposal.job,
                title=f"✅ Manager approved + auto-posted: {proposal.title}",
                body=f"{proposal.summary()}\n\nResult: {result}",
                requires_approval=False,
            )
            await self.notifier(report)

    async def propose(self) -> list[Proposal]:
        raise NotImplementedError

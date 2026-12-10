import asyncio
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable

import errorbox


Executor = Callable[["Proposal"], Awaitable[str]]


@dataclass
class Proposal:
    id: str
    job: str
    title: str
    body: str
    payload: dict = field(default_factory=dict)
    requires_approval: bool = True

    def summary(self) -> str:
        header = f"[{self.job.upper()}] {self.title}"
        body = self.body if len(self.body) <= 3500 else self.body[:3500] + "\n\n... (truncated)"
        return f"{header}\n\n{body}"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "job": self.job,
            "title": self.title,
            "body": self.body,
            "payload": self.payload,
            "requires_approval": self.requires_approval,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Proposal":
        return cls(
            id=data["id"],
            job=data["job"],
            title=data["title"],
            body=data["body"],
            payload=data.get("payload", {}),
            requires_approval=data.get("requires_approval", True),
        )


class ApprovalQueue:
    def __init__(self) -> None:
        self._pending: dict[str, Proposal] = {}
        self._executors: dict[str, Executor] = {}
        self._lock = asyncio.Lock()

    def register_executor(self, job: str, executor: Executor) -> None:
        self._executors[job] = executor

    async def submit(self, proposal: Proposal) -> None:
        async with self._lock:
            self._pending[proposal.id] = proposal

    def pending_ids(self) -> list[str]:
        return list(self._pending)

    def get(self, proposal_id: str) -> Proposal | None:
        return self._pending.get(proposal_id)

    async def auto_execute(self, proposal: Proposal) -> str:
        executor = self._executors.get(proposal.job)
        if executor is None:
            return f"(no executor registered for job '{proposal.job}')"
        try:
            return await executor(proposal)
        except Exception as exc:
            errorbox.record_error(
                proposal.job,
                f"dry-run executor fail ({proposal.title[:80]}): {type(exc).__name__}: {str(exc)[:150]}",
                heal="executor code check karo - approve karne se pehle pakda gaya",
            )
            return f"execution failed: {exc}"

    async def resolve(self, proposal_id: str, approved: bool) -> tuple[bool, str]:
        async with self._lock:
            proposal = self._pending.pop(proposal_id, None)
        if proposal is None:
            return False, "This proposal expired or was already handled."
        if not approved:
            return True, f"Rejected: {proposal.title}"
        executor = self._executors.get(proposal.job)
        if executor is None:
            return True, f"Approved but no executor registered for job '{proposal.job}'."
        try:
            result = await executor(proposal)
            return True, f"Done: {proposal.title}\n\n{result}"
        except Exception as exc:
            errorbox.record_error(
                proposal.job,
                f"APPROVED PAR EXECUTION FAIL ({proposal.title[:80]}): {type(exc).__name__}: {str(exc)[:150]}",
                heal="manager isi fail ko uthayega - agle run me fix/retry hoga",
            )
            return True, f"Approved but execution failed: {exc}"

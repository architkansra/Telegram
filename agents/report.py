import time

import state_store
import works

from agents.base import BaseAgent
from approvals import Proposal


class DailyReportAgent(BaseAgent):
    name = "report"

    async def propose(self) -> list[Proposal]:
        pending = self.queue.pending_ids()
        body = "\U0001f4ca Daily Report\n\n"
        if pending:
            body += f"\U0001f4dd PENDING APPROVALS: {len(pending)}\n\n"
            for number, proposal_id in enumerate(pending, 1):
                proposal = self.queue.get(proposal_id)
                if proposal is not None:
                    body += f"{number}. {proposal.title}\n\n"
        else:
            body += "\u2705 PENDING APPROVALS: 0 \u2014 sab auto-post ho gaya\n\n"
        today = time.strftime("%Y-%m-%d", time.gmtime())
        today_state = state_store.load().get("today", {})
        counts = today_state.get("counts", {}) if today_state.get("date") == today else {}
        body += "\U0001f4c8 AAJ KA PROGRESS\n\n"
        for work in works.CATALOG:
            done = counts.get(work.name, 0)
            expected = round(86400 / work.interval_seconds, 1)
            mark = "\u2705" if done >= expected else "\u23f3"
            body += f"{mark} {work.name}: {done}/{expected}\n"
        body += "\n"
        from llm import brain

        tip = await brain(
            "Give one short practical tip (max 120 characters) about "
            "automating online earning with AI agents.",
            big=False,
        )
        if tip:
            body += f"\U0001f4a1 TIP OF THE DAY\n{tip.strip()}"
        return [
            Proposal(
                id="pending",
                job=self.name,
                title="Daily Report",
                body=body,
                requires_approval=False,
            )
        ]

    async def execute(self, proposal: Proposal) -> str:
        return "report sent"

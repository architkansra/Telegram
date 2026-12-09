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

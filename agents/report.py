from agents.base import BaseAgent
from approvals import Proposal


class DailyReportAgent(BaseAgent):
    name = "report"

    async def propose(self) -> list[Proposal]:
        pending = self.queue.pending_ids()
        lines = [f"- pending approvals: {len(pending)}"]
        for proposal_id in pending:
            proposal = self.queue.get(proposal_id)
            if proposal is not None:
                lines.append(f"  - [{proposal.job}] {proposal.title}")
        from llm import brain

        tip = await brain(
            "Give one short practical tip (max 120 characters) about "
            "automating online earning with AI agents.",
            big=False,
        )
        body = "Daily report\n" + "\n".join(lines)
        if tip:
            body += f"\n\nTip of the day: {tip.strip()}"
        return [
            Proposal(
                id="pending",
                job=self.name,
                title="Daily report",
                body=body,
                requires_approval=False,
            )
        ]

    async def execute(self, proposal: Proposal) -> str:
        return "report sent"

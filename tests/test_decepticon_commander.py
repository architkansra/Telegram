import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

import decepticon_commander
import errorbox
import executors
import llm
import works
from approvals import ApprovalQueue, Proposal


def make_proposal():
    body = "# Decepticon commander task\n\n**Task:** Fix pipeline"
    return Proposal(
        id="pending",
        job="decepticon",
        title="Decepticon commander: Fix pipeline",
        body=body,
        payload={
            "slug": "fix-pipeline",
            "content": body,
            "task_id": "task-1",
            "task": "Fix pipeline",
        },
        requires_approval=True,
    )


class DecepticonCommanderTest(unittest.TestCase):
    def test_proposal_requires_approval_and_redacts_credentials(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "pending_manual.json").write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "id": "task-1",
                                "title": "MEDIUM_TOKEN=dummy-value missing",
                                "category": "key",
                                "status": "open",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with (
                patch.object(decepticon_commander.config, "STATE_DIR", tmp),
                patch.object(decepticon_commander.config, "GITHUB_REPO", "architkansra/Telegram"),
                patch.object(decepticon_commander.state_store, "load", return_value={}),
                patch.object(decepticon_commander.state_store, "save") as save,
            ):
                proposal = decepticon_commander.build_proposal()
        self.assertIsNotNone(proposal)
        self.assertTrue(proposal.requires_approval)
        self.assertNotIn("dummy-value", proposal.body)
        self.assertIn("[REDACTED]", proposal.body)
        save.assert_not_called()

    def test_catalog_registers_commander_with_approval(self):
        agents = works.build_work_agents(ApprovalQueue(), AsyncMock())
        commander = [agent for agent in agents if agent.name == "decepticon"]
        self.assertEqual(len(commander), 1)
        self.assertTrue(commander[0].work.owner_approval)
        self.assertIs(commander[0].work_executor, executors.exec_decepticon)

    def test_rejection_does_not_call_executor(self):
        async def run():
            queue = ApprovalQueue()
            proposal = make_proposal()
            proposal.id = "proposal-1"
            executor = AsyncMock(return_value="done")
            queue.register_executor("decepticon", executor)
            await queue.submit(proposal)
            await queue.resolve(proposal.id, False)
            executor.assert_not_awaited()

        asyncio.run(run())

    def test_approval_calls_executor_once(self):
        async def run():
            queue = ApprovalQueue()
            proposal = make_proposal()
            proposal.id = "proposal-1"
            executor = AsyncMock(return_value="done")
            queue.register_executor("decepticon", executor)
            await queue.submit(proposal)
            result = await queue.resolve(proposal.id, True)
            executor.assert_awaited_once_with(proposal)
            self.assertIn("Done", result[1])

        asyncio.run(run())

    def test_empty_brain_plan_archives_draft(self):
        async def run():
            proposal = make_proposal()
            with (
                patch.object(llm, "brain", new=AsyncMock(return_value="")),
                patch.object(executors, "_archive", new=AsyncMock(return_value="drafts/decepticon/test.md")) as archive,
                patch.object(decepticon_commander, "mark_task_planned") as mark_planned,
            ):
                result = await executors.exec_decepticon(proposal)
            self.assertIn("plan nahi mila", result)
            archive.assert_awaited_once_with(proposal)
            mark_planned.assert_not_called()

        asyncio.run(run())

    def test_approved_brain_plan_is_archived(self):
        async def run():
            proposal = make_proposal()
            plan = "Root cause: pipeline blocked\nNext step: review state guard"
            with (
                patch.object(llm, "brain", new=AsyncMock(return_value=plan)) as brain,
                patch.object(executors, "_archive", new=AsyncMock(return_value="drafts/decepticon/test.md")) as archive,
                patch.object(decepticon_commander, "mark_task_planned") as mark_planned,
            ):
                result = await executors.exec_decepticon(proposal)
            brain.assert_awaited_once()
            self.assertIn("Decepticon commander plan", result)
            self.assertIn("Root cause", result)
            archive.assert_awaited_once_with(proposal)
            mark_planned.assert_called_once_with("task-1")
            self.assertIn("Root cause", proposal.payload["content"])

        asyncio.run(run())

    def test_brain_failure_is_archived(self):
        async def run():
            proposal = make_proposal()
            with (
                patch.object(llm, "brain", new=AsyncMock(side_effect=RuntimeError("down"))),
                patch.object(errorbox, "record_error"),
                patch.object(executors, "_archive", new=AsyncMock(return_value="drafts/decepticon/test.md")) as archive,
                patch.object(decepticon_commander, "mark_task_planned") as mark_planned,
            ):
                result = await executors.exec_decepticon(proposal)
            self.assertIn("FAIL", result)
            archive.assert_awaited_once_with(proposal)
            mark_planned.assert_not_called()
            self.assertIn("FAIL", proposal.payload["content"])

        asyncio.run(run())

    def test_redact_handles_quoted_credentials(self):
        samples = [
            '{"MEDIUM_TOKEN": "dummy-value"}',
            "'api_key': 'dummy-value'",
            'TOKEN: dummy-value',
        ]
        for sample in samples:
            with self.subTest(sample=sample):
                redacted = decepticon_commander._redact(sample)
                self.assertNotIn("dummy-value", redacted)
                self.assertIn("[REDACTED]", redacted)


if __name__ == "__main__":
    unittest.main()

import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

import config
import decepticon_commander
import errorbox
import executors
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


class FakeResponse:
    def __init__(self, data):
        self.data = data

    def raise_for_status(self):
        return None

    def json(self):
        return self.data


class FakeClient:
    def __init__(self, fail=False):
        self.calls = []
        self.fail = fail

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False

    async def post(self, url, json=None):
        self.calls.append((url, json))
        if self.fail:
            raise RuntimeError("network down")
        if url.endswith("/threads"):
            return FakeResponse({"thread_id": "thread-1"})
        return FakeResponse({"run_id": "run-1", "status": "pending"})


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
                patch.object(config, "STATE_DIR", tmp),
                patch.object(config, "GITHUB_REPO", "architkansra/Telegram"),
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

    def test_missing_configuration_archives_draft(self):
        async def run():
            proposal = make_proposal()
            with (
                patch.object(config, "DECEPTICON_API_URL", ""),
                patch.object(config, "DECEPTICON_WORKSPACE_PATH", ""),
                patch.object(executors, "_archive", new=AsyncMock(return_value="drafts/decepticon/test.md")) as archive,
            ):
                result = await executors.exec_decepticon(proposal)
            archive.assert_awaited_once_with(proposal)
            self.assertIn("missing", result)
            self.assertIn("draft safe", result)

        asyncio.run(run())

    def test_approved_dispatch_uses_repo_scope_and_archives_result(self):
        async def run():
            proposal = make_proposal()
            client = FakeClient()
            with (
                patch.object(config, "DECEPTICON_API_URL", "http://decepticon.test"),
                patch.object(config, "DECEPTICON_WORKSPACE_PATH", "/workspace/telegram"),
                patch.object(config, "DECEPTICON_ASSISTANT", "soundwave"),
                patch.object(config, "DECEPTICON_SCAN_MODE", "quick"),
                patch.object(config, "GITHUB_REPO", "architkansra/Telegram"),
                patch.object(executors.httpx, "AsyncClient", return_value=client),
                patch.object(executors, "_archive", new=AsyncMock(return_value="drafts/decepticon/test.md")) as archive,
                patch.object(errorbox, "record_error"),
                patch.object(decepticon_commander, "mark_task_dispatched") as mark_dispatched,
            ):
                result = await executors.exec_decepticon(proposal)
            mark_dispatched.assert_called_once_with("task-1")
            self.assertEqual(len(client.calls), 2)
            run_url, run_json = client.calls[1]
            self.assertTrue(run_url.endswith("/threads/thread-1/runs"))
            scope = run_json["input"]["scan_scope"]
            self.assertEqual(scope["targets"], ["https://github.com/architkansra/Telegram"])
            self.assertIn("Out of scope", scope["instruction"])
            self.assertEqual(run_json["assistant_id"], "soundwave")
            self.assertIn("thread-1", result)
            self.assertIn("run-1", result)
            archive.assert_awaited_once_with(proposal)
            self.assertIn("Decepticon planning run", proposal.payload["content"])

        asyncio.run(run())

    def test_http_failure_is_archived(self):
        async def run():
            proposal = make_proposal()
            client = FakeClient(fail=True)
            with (
                patch.object(config, "DECEPTICON_API_URL", "http://decepticon.test"),
                patch.object(config, "DECEPTICON_WORKSPACE_PATH", "/workspace/telegram"),
                patch.object(executors.httpx, "AsyncClient", return_value=client),
                patch.object(executors, "_archive", new=AsyncMock(return_value="drafts/decepticon/test.md")) as archive,
                patch.object(errorbox, "record_error"),
                patch.object(decepticon_commander, "mark_task_dispatched") as mark_dispatched,
            ):
                result = await executors.exec_decepticon(proposal)
            mark_dispatched.assert_not_called()
            self.assertIn("FAIL", result)
            archive.assert_awaited_once_with(proposal)
            self.assertIn("FAIL", proposal.payload["content"])

        asyncio.run(run())


if __name__ == "__main__":
    unittest.main()

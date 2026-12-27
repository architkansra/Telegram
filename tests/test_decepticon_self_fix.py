import asyncio
import unittest
from subprocess import CompletedProcess
from unittest.mock import AsyncMock, patch

import config
import decepticon_commander
import decepticon_self_fix as self_fix
import errorbox
import executors
import llm
from approvals import ApprovalQueue, Proposal

PATCH = (
    "diff --git a/example.py b/example.py\n"
    "index 0000000..1111111 100644\n"
    "--- a/example.py\n"
    "+++ b/example.py\n"
    "@@ -1 +1 @@\n"
    "-old\n"
    "+new\n"
)
BLOCKED_PATCH = PATCH.replace("example.py", ".github/workflows/bot.yml")
PR_URL = "https://github.com/architkansra/Telegram/pull/999"


def make_proposal(stage, **payload):
    body = f"# Decepticon self-fix task\n\n**Task:** {payload.get('task', 'Fix pipeline')}"
    data = {
        "slug": "fix-pipeline",
        "content": body,
        "task_id": "task-1",
        "task": "Fix pipeline",
        "stage": stage,
        **payload,
    }
    return Proposal(
        id="pending",
        job="decepticon",
        title="Decepticon self-fix: Fix pipeline",
        body=body,
        payload=data,
        requires_approval=True,
    )


def successful_run(calls):
    def fake(args, cwd=None, input_text=None, timeout=120):
        calls.append((args, cwd, input_text))
        return CompletedProcess(args, 0, stdout="ok", stderr="")

    return fake


class FakeResponse:
    def raise_for_status(self):
        return None

    def json(self):
        return {"html_url": PR_URL}


class FakeClient:
    def __init__(self):
        self.requests = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False

    async def post(self, url, headers=None, json=None):
        self.requests.append((url, headers, json))
        return FakeResponse()


class DecepticonSelfFixTest(unittest.TestCase):
    def test_follow_up_creates_new_approval_card(self):
        async def run():
            queue = ApprovalQueue()
            notifier = AsyncMock()
            proposal = make_proposal("fix-1")
            with patch.object(executors, "_approval_context", (queue, notifier)):
                proposal_id = await executors._submit_follow_up(
                    proposal,
                    "Next stage",
                    "Yes = next stage",
                    {"stage": "fix-2"},
                )
            pending = queue.get(proposal_id)
            self.assertIsNotNone(pending)
            self.assertTrue(pending.requires_approval)
            self.assertEqual(pending.payload["stage"], "fix-2")
            notifier.assert_awaited_once_with(pending)

        asyncio.run(run())

    def test_stage_1_generates_patch_and_requests_apply_approval(self):
        async def run():
            proposal = make_proposal("fix-1")
            archive = AsyncMock(return_value="drafts/self-fix/patch.md")
            follow_up = AsyncMock()
            with patch.object(llm, "brain", new=AsyncMock(return_value="```diff\n" + PATCH + "```")):
                result = await self_fix.run(proposal, archive=archive, follow_up=follow_up)
            self.assertIn("Patch ready", result)
            archive.assert_awaited_once_with(proposal)
            follow_up.assert_awaited_once()
            self.assertEqual(follow_up.await_args.args[3]["stage"], "fix-2")
            self.assertEqual(proposal.payload["patch"], PATCH.strip())

        asyncio.run(run())

    def test_stage_1_rejects_blocked_patch(self):
        async def run():
            proposal = make_proposal("fix-1")
            archive = AsyncMock(return_value="drafts/self-fix/failure.md")
            follow_up = AsyncMock()
            with (
                patch.object(llm, "brain", new=AsyncMock(return_value=BLOCKED_PATCH)),
                patch.object(errorbox, "record_error"),
            ):
                result = await self_fix.run(proposal, archive=archive, follow_up=follow_up)
            self.assertIn("FAIL", result)
            follow_up.assert_not_awaited()
            archive.assert_awaited_once_with(proposal)

        asyncio.run(run())

    def test_validate_patch_allows_shell_script(self):
        shell_patch = PATCH.replace("example.py", "scripts/install_dependencies.sh")
        self.assertEqual(
            self_fix._validate_patch(shell_patch),
            ["scripts/install_dependencies.sh"],
        )

    def test_stage_2_runs_tests_and_requests_branch_push(self):
        async def run():
            proposal = make_proposal("fix-2", patch=PATCH)
            calls = []
            archive = AsyncMock(return_value="drafts/self-fix/tests.md")
            follow_up = AsyncMock()
            with patch.object(self_fix, "_run", side_effect=successful_run(calls)):
                result = await self_fix.run(proposal, archive=archive, follow_up=follow_up)
            self.assertIn("Tests pass", result)
            self.assertTrue(any("unittest" in args for args, _, _ in calls))
            follow_up.assert_awaited_once()
            self.assertEqual(follow_up.await_args.args[3]["stage"], "fix-3")

        asyncio.run(run())

    def test_stage_2_test_failure_stops_before_push(self):
        async def run():
            proposal = make_proposal("fix-2", patch=PATCH)
            calls = []

            def fake(args, cwd=None, input_text=None, timeout=120):
                calls.append((args, cwd, input_text))
                failed = "unittest" in args
                return CompletedProcess(args, 1 if failed else 0, stdout="fail" if failed else "ok", stderr="")

            archive = AsyncMock(return_value="drafts/self-fix/tests-fail.md")
            follow_up = AsyncMock()
            with (
                patch.object(self_fix, "_run", side_effect=fake),
                patch.object(errorbox, "record_error"),
            ):
                result = await self_fix.run(proposal, archive=archive, follow_up=follow_up)
            self.assertIn("Tests FAIL", result)
            follow_up.assert_not_awaited()
            archive.assert_awaited_once_with(proposal)

        asyncio.run(run())

    def test_stage_3_pushes_branch_and_requests_pr(self):
        async def run():
            proposal = make_proposal("fix-3", patch=PATCH, test_output="ok")
            calls = []
            archive = AsyncMock(return_value="drafts/self-fix/branch.md")
            follow_up = AsyncMock()
            with (
                patch.object(config, "GITHUB_TOKEN", "dummy-token"),
                patch.object(self_fix, "_run", side_effect=successful_run(calls)),
            ):
                result = await self_fix.run(proposal, archive=archive, follow_up=follow_up)
            self.assertIn("Branch push", result)
            self.assertTrue(any("push" in args for args, _, _ in calls))
            follow_up.assert_awaited_once()
            payload = follow_up.await_args.args[3]
            self.assertEqual(payload["stage"], "fix-4")
            self.assertTrue(payload["branch"].startswith("vibe/self-fix-"))

        asyncio.run(run())

    def test_stage_4_creates_draft_pr_and_marks_planned(self):
        async def run():
            proposal = make_proposal(
                "fix-4",
                branch="vibe/self-fix-test-123",
                test_output="152 tests passed",
            )
            client = FakeClient()
            archive = AsyncMock(return_value="drafts/self-fix/pr.md")
            with (
                patch.object(config, "GITHUB_TOKEN", "dummy-token"),
                patch.object(config, "GITHUB_REPO", "architkansra/Telegram"),
                patch.object(config, "GITHUB_BRANCH", "vibe/telegram-earning-bot-3c4ce3"),
                patch.object(self_fix.httpx, "AsyncClient", return_value=client),
                patch.object(decepticon_commander, "mark_task_planned") as mark_planned,
            ):
                result = await self_fix.run(proposal, archive=archive, follow_up=AsyncMock())
            self.assertIn(PR_URL, result)
            mark_planned.assert_called_once_with("task-1")
            self.assertEqual(len(client.requests), 1)
            _, _, payload = client.requests[0]
            self.assertTrue(payload["draft"])
            self.assertEqual(payload["head"], "vibe/self-fix-test-123")
            self.assertEqual(payload["base"], "vibe/telegram-earning-bot-3c4ce3")

        asyncio.run(run())


if __name__ == "__main__":
    unittest.main()

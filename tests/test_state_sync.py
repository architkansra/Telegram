import os
import os
import tempfile
import time
import unittest
from unittest.mock import AsyncMock, patch

import executors
import posting_schedule
import state_store


class StateSyncTest(unittest.IsolatedAsyncioTestCase):
    async def test_force_commit_bypasses_state_throttle(self):
        path = "state/posting_schedule.json"
        with (
            patch.object(executors, "_put_contents", new=AsyncMock(return_value=True)) as put,
            patch.dict(executors._state_pending, {}, clear=True),
            patch.dict(executors._state_flush_ts, {path: time.time()}, clear=True),
        ):
            result = await executors.commit_site_file(path, "{}", force=True)
            self.assertTrue(result)
            put.assert_awaited_once_with(path, "{}")
            self.assertNotIn(path, executors._state_pending)

    async def test_regular_state_commit_keeps_throttle(self):
        path = "state/posting_schedule.json"
        with (
            patch.object(executors, "_put_contents", new=AsyncMock(return_value=True)) as put,
            patch.dict(executors._state_pending, {}, clear=True),
            patch.dict(executors._state_flush_ts, {path: time.time()}, clear=True),
        ):
            result = await executors.commit_site_file(path, "pending")
            self.assertTrue(result)
            put.assert_not_awaited()
            self.assertEqual(executors._state_pending[path], "pending")

    async def test_failed_force_commit_is_retained_for_retry(self):
        path = "state/posting_schedule.json"
        with (
            patch.object(executors, "_put_contents", new=AsyncMock(return_value=False)),
            patch.dict(executors._state_pending, {}, clear=True),
            patch.dict(executors._state_flush_ts, {}, clear=True),
        ):
            result = await executors.commit_site_file(path, "pending", force=True)
            self.assertFalse(result)
            self.assertEqual(executors._state_pending[path], "pending")

    async def test_posting_schedule_uses_forced_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "posting_schedule.json")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("{}")
            with (
                patch.object(posting_schedule, "SCHEDULE_PATH", path),
                patch.object(executors, "commit_site_file", new=AsyncMock(return_value=True)) as commit,
            ):
                self.assertTrue(await posting_schedule.instant_commit(force=True))
        self.assertTrue(commit.await_args.kwargs["force"])

    async def test_contents_conflict_does_not_retry_overwrite(self):
        class Response:
            def __init__(self, status_code, data):
                self.status_code = status_code
                self.data = data

            def json(self):
                return self.data

        class Client:
            def __init__(self):
                self.put_calls = 0

            async def __aenter__(self):
                return self

            async def __aexit__(self, *args):
                return None

            async def get(self, *args, **kwargs):
                return Response(200, {"sha": "old"})

            async def put(self, *args, **kwargs):
                self.put_calls += 1
                return Response(422, {})

        client = Client()
        with (
            patch.object(executors.httpx, "AsyncClient", return_value=client),
            patch.object(executors.config, "GITHUB_TOKEN", "token"),
            patch.object(executors.config, "GITHUB_REPO", "owner/repo"),
            patch.object(executors.config, "GITHUB_BRANCH", "main"),
            patch("errorbox.record_error"),
        ):
            result = await executors._put_contents("state/test.json", "{}")
        self.assertFalse(result)
        self.assertEqual(client.put_calls, 1)

    def test_update_offset_is_monotonic(self):
        self.assertEqual(state_store.max_update_offset(None, "10", 5, None), 10)
        self.assertEqual(state_store.max_update_offset(20, 10), 20)
        self.assertIsNone(state_store.max_update_offset(None, "invalid"))


if __name__ == "__main__":
    unittest.main()

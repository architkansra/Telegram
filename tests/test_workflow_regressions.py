import os
import re
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import errorbox
import poke
import router
import watchdog


ROOT = Path(__file__).resolve().parents[1]


class WorkflowRegressionTest(unittest.TestCase):
    def test_self_chain_removed_and_poke_covers_all_workflows(self):
        for name in ("bot", "fill", "post"):
            text = (ROOT / ".github" / "workflows" / f"{name}.yml").read_text(encoding="utf-8")
            self.assertNotIn("Self-chain", text, name)
            self.assertNotIn("CURRENT_RUN_ID", text, name)
            if name in ("bot", "fill"):
                self.assertNotIn("actions: write", text, name)
        poke_source = (ROOT / "poke.py").read_text(encoding="utf-8")
        for name in ("bot", "fill", "post"):
            self.assertIn(f"{name}_needs_poke", poke_source)
            self.assertIn(f"dispatch_{name}", poke_source)

    def test_state_workflows_share_concurrency_and_cookie_secret_wiring(self):
        groups = []
        for name in ("bot", "fill", "post"):
            text = (ROOT / ".github" / "workflows" / f"{name}.yml").read_text(encoding="utf-8")
            match = re.search(r"(?m)^  group: (.+)$", text)
            self.assertIsNotNone(match, name)
            groups.append(match.group(1))
        self.assertEqual(groups, ["telegram-state"] * 3)
        for name in ("bot", "post"):
            text = (ROOT / ".github" / "workflows" / f"{name}.yml").read_text(encoding="utf-8")
            self.assertIn("YOUTUBE_COOKIES: ${{ secrets.YOUTUBE_COOKIES }}", text)
            self.assertIn("INSTAGRAM_COOKIES: ${{ secrets.INSTAGRAM_COOKIES }}", text)

    def test_post_workflow_has_platform_publishing_credentials(self):
        text = (ROOT / ".github" / "workflows" / "post.yml").read_text(encoding="utf-8")
        for key in (
            "IG_ACCESS_TOKEN",
            "IG_APP_ID",
            "IG_APP_SECRET",
            "IG_DRY_RUN",
            "YT_CLIENT_ID",
            "YT_CLIENT_SECRET",
            "YT_REFRESH_TOKEN",
            "YT_DRY_RUN",
        ):
            self.assertIn(f"{key}:", text)

    def test_poke_skips_recent_completed_run(self):
        latest = {"status": "completed", "updated_at": datetime.now(timezone.utc).isoformat()}
        with patch.object(poke, "_workflow_runs", return_value=[latest]):
            self.assertIs(poke.bot_needs_poke(), False)

    def test_poke_dispatches_after_cooldown(self):
        latest = {
            "status": "completed",
            "updated_at": (datetime.now(timezone.utc) - timedelta(minutes=31)).isoformat(),
        }
        with patch.object(poke, "_workflow_runs", return_value=[latest]):
            self.assertIs(poke.bot_needs_poke(), True)

    def test_poke_skips_all_recent_workflows(self):
        latest = {"status": "completed", "updated_at": datetime.now(timezone.utc).isoformat()}
        with (
            patch.object(poke, "_workflow_runs", return_value=[latest]),
            patch.object(poke, "dispatch_bot") as dispatch_bot,
            patch.object(poke, "dispatch_fill") as dispatch_fill,
            patch.object(poke, "dispatch_post") as dispatch_post,
        ):
            code = poke.main()
        self.assertEqual(code, 0)
        dispatch_bot.assert_not_called()
        dispatch_fill.assert_not_called()
        dispatch_post.assert_not_called()

    def test_poke_api_failure_does_not_dispatch_bot(self):
        failure = subprocess.CompletedProcess([], 1, stdout="", stderr="403")
        with (
            patch.object(poke, "_gh", return_value=failure),
            patch.object(poke, "dispatch_bot") as dispatch,
            patch.object(poke, "fill_needs_poke", return_value=False),
            patch.object(poke, "post_needs_poke", return_value=False),
        ):
            code = poke.main()
        self.assertEqual(code, 1)
        dispatch.assert_not_called()

    def test_poke_fill_api_failure_does_not_dispatch_fill(self):
        failure = subprocess.CompletedProcess([], 1, stdout="", stderr="403")
        with (
            patch.object(poke, "bot_needs_poke", return_value=False),
            patch.object(poke, "_gh", return_value=failure),
            patch.object(poke, "post_needs_poke", return_value=False),
            patch.object(poke, "dispatch_fill") as dispatch,
        ):
            code = poke.main()
        self.assertEqual(code, 1)
        dispatch.assert_not_called()

    def test_poke_still_dispatches_when_bot_is_inactive(self):
        with (
            patch.object(poke, "bot_needs_poke", return_value=True),
            patch.object(poke, "dispatch_bot", return_value=True) as dispatch,
            patch.object(poke, "fill_needs_poke", return_value=False),
            patch.object(poke, "post_needs_poke", return_value=False),
        ):
            code = poke.main()
        self.assertEqual(code, 0)
        dispatch.assert_called_once_with()

    def test_watchdog_api_paths_use_actual_repository(self):
        with patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/repo"}):
            self.assertEqual(watchdog._api_path("/actions/runs"), "repos/owner/repo/actions/runs")
            self.assertEqual(watchdog._api_path(), "repos/owner/repo")

    def test_watchdog_resurrect_skips_when_status_is_unknown(self):
        with (
            patch.object(watchdog, "_gh_api", side_effect=RuntimeError("403")),
            patch.object(watchdog.subprocess, "run") as run,
        ):
            self.assertIsNone(watchdog.bot_run_active())
            self.assertFalse(watchdog.resurrect())
            run.assert_not_called()

    def test_watchdog_commit_uses_state_guard(self):
        with (
            patch("state_guard.sync", return_value=0) as sync,
            patch.object(watchdog.subprocess, "run"),
        ):
            watchdog.commit_files()
        sync.assert_called_once_with(
            watchdog.BRANCH,
            (watchdog.WATCHDOG_DIR, "state/bombs", "state/errors.jsonl"),
            "watchdog: 15-min report + bomb tracker update",
        )


class RoutingRegressionTest(unittest.TestCase):
    def test_router_restores_all_eight_lanes(self):
        expected = {"clips", "posts", "fails", "errors", "manual", "suggestions", "money", "status"}
        self.assertEqual(set(router.LANES), expected)
        self.assertEqual(set(router.LANE_LABELS), expected)
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(router, "ROUTES_PATH", os.path.join(tmp, "routes.json")):
                for index, lane in enumerate(router.LANES, 1):
                    self.assertTrue(router.set_route(lane, index))
                with patch("httpx.post") as post:
                    post.return_value.status_code = 200
                    self.assertTrue(router.send_lane("status", "report", token="test-token"))
                    self.assertTrue(router.send_lane("errors", "errors", token="test-token"))
                self.assertEqual(post.call_count, 2)

    def test_errorbox_routes_money_suggestions_and_posts(self):
        with (
            patch.object(errorbox, "_append"),
            patch.object(errorbox, "_lane_fire") as fire,
        ):
            errorbox.record_event("sale", "shop", "sale")
            errorbox.record_event("suggestion", "radar", "idea")
            errorbox.record_event("posted", "ig_poster", "posted")
        self.assertEqual([call.args[0] for call in fire.call_args_list], ["money", "suggestions", "posts"])


if __name__ == "__main__":
    unittest.main()

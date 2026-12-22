import asyncio
import unittest
from unittest.mock import AsyncMock, patch

import clip_pipeline
import clip_team


class ClipTeamTest(unittest.TestCase):
    def test_council_list_includes_linked_skills(self):
        expected = {
            "scraping-tiktok-videos-by-hashtag",
            "tiktok-scraper",
            "web-crawler",
            "bilibili-video-download",
            "youtube-downloader",
            "download-video",
            "ultimate-browsing",
            "tiktok",
            "how-to-download-twitch-videos",
            "youtube-downloader-skillsafe",
            "youtube-downloader-code-ai",
        }
        self.assertTrue(expected.issubset(set(clip_team.COUNCIL_SKILLS)))

    def test_council_plan_uses_bounded_skill_loader(self):
        with (
            patch("skill_loader.load_many", return_value=[("download-video", "public only")]) as load_many,
            patch("llm.council", new=AsyncMock(return_value={"answers": {}})) as council,
        ):
            result = asyncio.run(clip_team._council_plan("download fail", {"brand": "Test"}, {"title": "Video"}))
        load_many.assert_called_once_with(clip_team.COUNCIL_SKILLS)
        question = council.call_args.args[0]
        self.assertIn("[download-video]\npublic only", question)
        self.assertIn("Do not install or run new skills without owner approval.", question)
        self.assertEqual(result, {"answers": {}})

    def test_fallback_success_uses_alternate_video(self):
        campaign = {"brand": "Test Brand"}
        video = {"video_id": "original123", "title": "Test video"}
        alternate = {"video_id": "alternate123", "title": "Test video alternate"}
        with (
            patch.object(clip_team, "_alternate_videos", new=AsyncMock(return_value=[alternate])),
            patch.object(clip_team, "_council_plan", new=AsyncMock()) as council,
            patch("clip_pipeline.make_clip", return_value={"out": "clip.mp4"}) as make_clip,
            patch("errorbox.record_event"),
        ):
            result = asyncio.run(clip_team.team_solve("download fail", campaign, video))
        self.assertEqual(result["fallback"]["out"], "clip.mp4")
        make_clip.assert_called_once_with(campaign, alternate, True)
        council.assert_not_awaited()

    def test_fallback_failure_runs_council_and_discovery(self):
        campaign = {"brand": "Test Brand"}
        video = {"video_id": "original123", "title": "Test video"}
        with (
            patch.object(clip_team, "_alternate_videos", new=AsyncMock(return_value=[])),
            patch.object(clip_team, "_council_plan", new=AsyncMock(return_value={"answers": {"brain": "try api-anything"}})) as council,
            patch("skill_discovery.record_candidates", return_value=[]) as discover,
            patch("errorbox.record_event"),
        ):
            result = asyncio.run(clip_team.team_solve("download fail", campaign, video))
        self.assertIsNone(result["fallback"])
        council.assert_awaited_once()
        discover.assert_called_once_with("download fail", work="clip_team")

    def test_team_retry_does_not_duplicate_discovery(self):
        campaign = {"brand": "Test Brand"}
        video = {"video_id": "original123", "title": "Test video"}
        with (
            patch("skill_discovery.record_candidates") as discover,
            patch("clip_team.team_solve", new=AsyncMock()) as solve,
        ):
            clip_pipeline._discover_skill_help("download fail", campaign, video, True)
        discover.assert_not_called()
        solve.assert_not_awaited()

    def test_failure_hook_schedules_team_solve_inside_event_loop(self):
        campaign = {"brand": "Test Brand"}
        video = {"video_id": "original123", "title": "Test video"}

        async def scenario():
            with patch("clip_team.team_solve", new=AsyncMock()) as solve:
                clip_pipeline._discover_skill_help("download fail", campaign, video)
                await asyncio.sleep(0)
                solve.assert_called_once_with("download fail", campaign, video)

        asyncio.run(scenario())


if __name__ == "__main__":
    unittest.main()

import asyncio
import json
import os
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

import clip_pipeline
import clip_team
import skill_discovery
import skill_loader
import source_capture


class FakeAsyncClient:
    def __init__(self, *args, **kwargs):
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        pass

    def json(self):
        return self.payload


class YoutubeClippingSkillsTest(unittest.TestCase):
    def test_video_skills_are_loadable(self):
        skills_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "skills"))
        sources = {
            "youtube-search-downloader": "https://github.com/calvintvu/youtube-search-downloader",
            "youtube-search-app": "https://github.com/Z-42/youtube-search-app",
            "yt-dlp": "https://github.com/yt-dlp/yt-dlp",
            "api-anything": "https://github.com/goodnight000/api-anything",
            "obscura": "https://github.com/h4ckf0r0day/obscura",
            "reverse-api-engineer": "https://github.com/kalil0321/reverse-api-engineer",
            "skills-cli": "https://github.com/vercel-labs/skills",
            "awesome-llm-apps": "https://github.com/Shubhamsaboo/awesome-llm-apps",
            "universal-video": "https://github.com/yt-dlp/yt-dlp",
            "streamlink": "https://github.com/streamlink/streamlink",
            "scraping-tiktok-videos-by-hashtag": "https://skills.sh/apidojo-io/apidojo-skills/scraping-tiktok-videos-by-hashtag",
            "tiktok-scraper": "https://skills.sh/apidojo-io/social-media-skills/tiktok-scraper",
            "web-crawler": "https://skills.sh/starchild-ai-agent/official-skills/web-crawler",
            "bilibili-video-download": "https://skills.sh/yutto-dev/yutto/bilibili-video-download",
            "youtube-downloader": "https://skills.sh/fernandezbaptiste/claude-code-skills/youtube-downloader",
            "download-video": "https://skills.sh/feiskyer/video-skills/download-video",
            "blocker-playbook": "https://skills.sh",
            "ultimate-browsing": "https://skills.sh/code-yeongyu/lazycodex/ultimate-browsing",
            "tiktok": "https://skills.sh/lusor-ai/lusor/tiktok",
            "how-to-download-twitch-videos": "https://skills.sh/serpdownloaders/skills/how-to-download-twitch-videos",
            "youtube-downloader-skillsafe": "https://skills.sh/api.skillsafe.ai/youtube-downloader",
            "youtube-downloader-code-ai": "https://skills.sh/nguyendinhquocx/code-ai/youtube-downloader",
        }
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(skill_loader, "STATE_DIR", tmp), patch.object(skill_loader, "SKILLS_DIR", skills_dir):
                skill_loader._cache.clear()
                self.addCleanup(skill_loader._cache.clear)
                for name, source in sources.items():
                    self.assertIn(source, skill_loader.load(name))
                self.assertIn(
                    "https://skills.sh/nguyendinhquocx/code-ai/youtube-downloader",
                    skill_loader.load("youtube-downloader"),
                )

    def test_council_skills_fit_default_prompt_budget(self):
        skills_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "skills"))
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(skill_loader, "STATE_DIR", tmp), patch.object(skill_loader, "SKILLS_DIR", skills_dir):
                skill_loader._cache.clear()
                self.addCleanup(skill_loader._cache.clear)
                loaded = skill_loader.load_many(clip_team.COUNCIL_SKILLS)
        self.assertEqual([name for name, _ in loaded], list(clip_team.COUNCIL_SKILLS))

    def test_load_many_preserves_order_and_prompt_budget(self):
        documents = {"first": "aa", "second": "bb", "third": "cc"}
        with patch.object(skill_loader, "load", side_effect=lambda name: documents.get(name, "")):
            loaded = skill_loader.load_many(["first", "missing", "second", "third"], max_chars=4)
        self.assertEqual(loaded, [("first", "aa"), ("second", "bb")])

    def test_search_youtube_parses_and_limits_results(self):
        output = (
            "abc12345678\tTest &amp; Video\t20260101\thttps://www.youtube.com/watch?v=abc12345678\n"
            "private12345	private video\t20260101\t\n"
            "def12345678\tSecond Video\tNA\tNA\n"
        )
        with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, stdout=output, stderr="")) as run:
            results = source_capture.search_youtube("  Test   Brand  ", limit=2)
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["title"], "Test & Video")
        self.assertEqual(results[1]["url"], "https://www.youtube.com/watch?v=def12345678")
        self.assertEqual(results[1]["published"], "")
        self.assertIn("ytsearch2:Test Brand", run.call_args.args[0])

    def test_api_anything_fallback_parses_youtube_results(self):
        response = {
            "ok": True,
            "data": [
                {"id": "abc12345678", "title": "Fallback Video", "channel": "Test Channel"},
                {"id": "private12345", "title": "private video", "channel": "Test Channel"},
            ],
        }
        with patch("anything_api.call", new=AsyncMock(return_value=response)) as call:
            results = asyncio.run(source_capture.search_youtube_api_anything("Test Brand"))
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["video_id"], "abc12345678")
        self.assertEqual(results[0]["url"], "https://www.youtube.com/watch?v=abc12345678")
        call.assert_awaited_once_with(
            "youtube",
            "search",
            {"q": "Test Brand"},
            fields="id,title,channel",
            timeout=45,
        )

    def test_search_candidates_skip_campaigns_with_sources(self):
        fake_campaign_radar = SimpleNamespace(
            eligible_joined_campaigns=lambda: [
                {"brand": "No Source", "sources": []},
                {"brand": "Has Source", "sources": ["https://example.com/video"]},
            ]
        )
        with patch.dict(sys.modules, {"campaign_radar": fake_campaign_radar}):
            candidates = source_capture._youtube_search_candidates()
        self.assertEqual([camp["brand"] for camp in candidates], ["No Source"])

    def test_search_result_flows_into_clip_targets(self):
        camp = {"brand": "Test Brand", "title": "Campaign", "sources": []}
        search_result = {
            "video_id": "abc12345678",
            "title": "Test Brand video",
            "published": "20260101",
            "url": "https://www.youtube.com/watch?v=abc12345678",
            "kind": "youtube",
        }
        with tempfile.TemporaryDirectory() as tmp:
            videos_path = os.path.join(tmp, "videos.jsonl")
            state_path = os.path.join(tmp, "state.json")
            with (
                patch.object(source_capture, "STATE_DIR", tmp),
                patch.object(source_capture, "VIDEOS_PATH", videos_path),
                patch.object(source_capture, "STATE_PATH", state_path),
                patch.object(source_capture, "RULES_DIR", os.path.join(tmp, "rules")),
                patch.object(source_capture, "_campaign_sources", return_value=[]),
                patch.object(source_capture, "_campaign_twitch_handles", return_value=[]),
                patch.object(source_capture, "_youtube_search_candidates", return_value=[camp]),
                patch.object(source_capture, "search_youtube", return_value=[search_result]) as search,
                patch.object(source_capture, "_record"),
                patch("httpx.AsyncClient", FakeAsyncClient),
            ):
                state = asyncio.run(source_capture.run_once())
                self.assertEqual(state["searches"], 1)
                self.assertEqual(state["new_videos"], 1)
                self.assertEqual(state["search_cursor"], 1)
                search.assert_called_once_with("Test Brand")
                with open(videos_path, encoding="utf-8") as handle:
                    entries = [json.loads(line) for line in handle if line.strip()]
                self.assertEqual(entries[0]["campaign"], "Test Brand")
                self.assertEqual(entries[0]["source"], "ytsearch:Test Brand")
                with (
                    patch("campaign_radar.eligible_joined_campaigns", return_value=[camp]),
                    patch.object(clip_pipeline, "STATE_DIR", os.path.join(tmp, "clip_state")),
                    patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "clip_state", "manifest.jsonl")),
                ):
                    targets = clip_pipeline.targets()
                self.assertEqual(len(targets), 1)
                self.assertEqual(targets[0]["video"]["video_id"], "abc12345678")

    def test_run_once_uses_api_anything_when_yt_dlp_fails(self):
        camp = {"brand": "Test Brand", "title": "Campaign", "sources": []}
        search_result = {
            "video_id": "abc12345678",
            "title": "Fallback Video",
            "url": "https://www.youtube.com/watch?v=abc12345678",
            "kind": "youtube",
        }
        with tempfile.TemporaryDirectory() as tmp:
            with (
                patch.object(source_capture, "STATE_DIR", tmp),
                patch.object(source_capture, "VIDEOS_PATH", os.path.join(tmp, "videos.jsonl")),
                patch.object(source_capture, "STATE_PATH", os.path.join(tmp, "state.json")),
                patch.object(source_capture, "RULES_DIR", os.path.join(tmp, "rules")),
                patch.object(source_capture, "_campaign_sources", return_value=[]),
                patch.object(source_capture, "_campaign_twitch_handles", return_value=[]),
                patch.object(source_capture, "_youtube_search_candidates", return_value=[camp]),
                patch.object(source_capture, "search_youtube", return_value=[]),
                patch.object(source_capture, "search_youtube_api_anything", new=AsyncMock(return_value=[search_result])) as fallback,
                patch.object(source_capture, "_record"),
                patch("httpx.AsyncClient", FakeAsyncClient),
            ):
                state = asyncio.run(source_capture.run_once())
            self.assertEqual(state["new_videos"], 1)
            fallback.assert_awaited_once_with("Test Brand")

    def test_skill_discovery_parses_and_caches_results(self):
        payload = {
            "skills": [
                {
                    "id": "vercel-labs/agent-skills/ffmpeg-help",
                    "name": "ffmpeg-help",
                    "source": "vercel-labs/agent-skills",
                    "installs": 120,
                }
            ]
        }
        skill_discovery._cache.clear()
        self.addCleanup(skill_discovery._cache.clear)
        with patch("httpx.get", return_value=FakeResponse(payload)) as get:
            first = skill_discovery.find_skills("ffmpeg cut fail")
            second = skill_discovery.find_skills("ffmpeg cut fail")
        self.assertEqual(first, second)
        self.assertEqual(first[0]["name"], "ffmpeg-help")
        self.assertEqual(first[0]["url"], "https://skills.sh/vercel-labs/agent-skills/ffmpeg-help")
        get.assert_called_once_with(skill_discovery.SEARCH_URL, params={"q": "ffmpeg cut fail"}, timeout=15)

    def test_record_candidates_saves_discovery_event_and_sends_clip_message(self):
        candidates = [{
            "name": "ffmpeg-help",
            "source": "example/skills",
            "url": "https://skills.sh/example/skills/ffmpeg-help",
        }]
        with (
            patch.object(skill_discovery, "find_skills", return_value=candidates),
            patch("errorbox.record_event") as event,
            patch("router.send_lane") as send_lane,
        ):
            result = skill_discovery.record_candidates("ffmpeg cut fail", work="clip_pipeline")
        self.assertEqual(result, candidates)
        event.assert_called_once_with(
            "skill_discovery",
            "clip_pipeline",
            "ffmpeg-help https://skills.sh/example/skills/ffmpeg-help",
        )
        send_lane.assert_called_once()
        self.assertEqual(send_lane.call_args.args[0], "clips")
        self.assertIn("/installskill example/skills@ffmpeg-help", send_lane.call_args.args[1])

    def test_install_requires_explicit_approval(self):
        with patch("subprocess.run") as run:
            result = skill_discovery.install_and_run("example/skills", "ffmpeg-help", False)
        self.assertEqual(result["reason"], "approval_required")
        run.assert_not_called()

    def test_install_failure_uninstalls_skill(self):
        with patch("subprocess.run") as run:
            run.side_effect = [
                subprocess.CompletedProcess([], 1, stdout="", stderr="fail"),
                subprocess.CompletedProcess([], 0, stdout="", stderr=""),
            ]
            result = skill_discovery.install_and_run("example/skills", "ffmpeg-help", True)
        self.assertFalse(result["ok"])
        self.assertEqual(result["reason"], "install_failed")
        self.assertTrue(result["cleanup"]["ok"])
        self.assertEqual(run.call_args_list[1].args[0][:4], ["npx", "skills", "remove", "example/skills"])

    def test_run_failure_uninstalls_skill(self):
        with patch("subprocess.run") as run:
            run.side_effect = [
                subprocess.CompletedProcess([], 0, stdout="", stderr=""),
                subprocess.CompletedProcess([], 1, stdout="", stderr="fail"),
                subprocess.CompletedProcess([], 0, stdout="", stderr=""),
            ]
            result = skill_discovery.install_and_run("example/skills", "ffmpeg-help", True)
        self.assertFalse(result["ok"])
        self.assertEqual(result["reason"], "run_failed")
        self.assertTrue(result["cleanup"]["ok"])

    def test_finish_skill_uninstalls_on_unsuccessful_task(self):
        with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, stdout="", stderr="")) as run:
            result = skill_discovery.finish_skill("example/skills", "ffmpeg-help", False)
        self.assertTrue(result["uninstalled"]["ok"])
        run.assert_called_once()

    def test_clip_failure_hook_requests_skill_discovery(self):
        with patch("skill_discovery.record_candidates") as record:
            clip_pipeline._discover_skill_help("yt-dlp download fail")
        record.assert_called_once_with("yt-dlp download fail", work="clip_pipeline")


if __name__ == "__main__":
    unittest.main()

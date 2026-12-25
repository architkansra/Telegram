import asyncio
import json
import os
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock, MagicMock, patch

import campaign_compliance
import clip_pipeline
import executors
import llm
import source_capture
from approvals import Proposal


class FakeResponse:
    def __init__(self, payload=None, status_code=200, text=""):
        self.payload = payload
        self.status_code = status_code
        self.text = text

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")

    def json(self):
        if isinstance(self.payload, Exception):
            raise self.payload
        return self.payload


class FakeAsyncClient:
    def __init__(self, responses=None, *args, **kwargs):
        self.responses = list(responses or [])
        self.urls = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False

    async def post(self, url, **kwargs):
        self.urls.append(url)
        return self.responses.pop(0)


class PipelineRegressionTest(unittest.TestCase):
    def test_humanizer_uses_evolved_skill_without_os_scope_error(self):
        import skill_loader

        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = os.path.join(tmp, "skills")
            os.makedirs(skill_dir)
            with open(os.path.join(skill_dir, "humanizer.md"), "w", encoding="utf-8") as handle:
                handle.write("evolved-humanizer-skill")
            with (
                patch.object(skill_loader, "STATE_DIR", tmp),
                patch.object(skill_loader, "load", return_value="evolved-humanizer-skill"),
                patch.object(llm, "_HUMANIZER_SKILL_CACHE", ""),
            ):
                self.assertEqual(llm._humanizer_system(), "evolved-humanizer-skill")

    def test_github_models_uses_current_generic_adapter(self):
        messages = [{"role": "user", "content": "hello"}]
        with (
            patch.object(llm.config, "GITHUB_TOKEN", "test-token"),
            patch.object(llm, "_cooldown_ok", return_value=True),
            patch.object(llm, "_generic_brain", new=AsyncMock(return_value="ok")) as generic,
            patch("httpx.AsyncClient", side_effect=AssertionError("legacy HTTP path")),
        ):
            result = asyncio.run(llm._github_models(messages, 0.8, 123))
        self.assertEqual(result, "ok")
        generic.assert_awaited_once_with(
            "github_models",
            "https://models.github.ai/inference/chat/completions",
            "test-token",
            "openai/gpt-4.1-mini",
            messages,
            0.8,
            123,
        )

    def test_generic_brain_marks_malformed_json_for_cooldown(self):
        response = FakeResponse({"choices": [{"message": {"content": "ok"}}]})
        client = FakeAsyncClient([response])
        error = json.JSONDecodeError("bad json", "", 0)
        with (
            patch("httpx.AsyncClient", return_value=client),
            patch.object(llm, "_content", side_effect=error),
            patch.object(llm, "_mark_brain_fail") as mark_fail,
            patch("errorbox.record_brain_fail"),
        ):
            result = asyncio.run(llm._generic_brain("test", "https://example.com", "key", "model", [], 0.8, 10))
        self.assertEqual(result, "")
        mark_fail.assert_called_once_with("test")

    def test_hashnode_uses_canonical_graphql_endpoint(self):
        client = FakeAsyncClient([
            FakeResponse({"data": {"publication": {"id": "pub"}}}),
            FakeResponse({"data": {"createPost": {"post": {"url": "https://hashnode.dev/post"}}}}),
        ])
        proposal = Proposal(
            id="1",
            job="hashnode",
            title="Title",
            body="Body",
            payload={"topic": "AI", "content": "Content"},
        )
        with (
            patch.object(executors.config, "HASHNODE_API_KEY", "token"),
            patch.object(executors.config, "HASHNODE_HOST", "example.hashnode.dev"),
            patch("httpx.AsyncClient", return_value=client),
            patch.object(executors, "_archive", new=AsyncMock(return_value="drafts/hashnode/test.md")),
        ):
            result = asyncio.run(executors.exec_hashnode(proposal))
        self.assertIn("https://hashnode.dev/post", result)
        self.assertEqual(client.urls, ["https://gql.hashnode.com/", "https://gql.hashnode.com/"])

    def test_yt_dlp_retries_format_unavailable_with_best(self):
        commands = []

        def run(cmd, **kwargs):
            commands.append(cmd)
            if len(commands) == 1:
                return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="Requested format is not available")
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

        with patch("clip_pipeline.subprocess.run", side_effect=run):
            result = clip_pipeline._run_yt_dlp(["yt-dlp", "-f", "best[height<=720]", "https://example.com/v"])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(len(commands), 2)
        self.assertEqual(commands[1][commands[1].index("-f") + 1], "best")

    def test_yt_dlp_does_not_retry_cookie_errors(self):
        response = subprocess.CompletedProcess([], 1, stdout="", stderr="cookies required")
        with patch("clip_pipeline.subprocess.run", return_value=response) as run:
            result = clip_pipeline._run_yt_dlp(["yt-dlp", "-f", "best", "https://example.com/v"])
        self.assertEqual(result.returncode, 1)
        run.assert_called_once()

    def test_clip_defaults_and_encoding_improve_duration_and_quality(self):
        commands = {}
        with tempfile.TemporaryDirectory() as tmp:
            def download(cmd, **kwargs):
                commands["download"] = cmd
                cookie_path = cmd[cmd.index("--cookies") + 1]
                commands["cookie_path"] = cookie_path
                with open(cookie_path, encoding="utf-8") as handle:
                    commands["cookie_data"] = handle.read()
                commands["cookie_mode"] = os.stat(cookie_path).st_mode & 0o777
                output = cmd[cmd.index("-o") + 1]
                with open(output, "wb") as handle:
                    handle.write(b"download")
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            def cut(cmd, **kwargs):
                commands["cut"] = cmd
                with open(cmd[-1], "wb") as handle:
                    handle.write(b"clip")
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            with (
                patch.object(clip_pipeline, "CLIPS_DIR", tmp),
                patch.object(clip_pipeline.config, "YOUTUBE_COOKIES", "cookie-data"),
                patch.object(clip_pipeline, "_run_yt_dlp", side_effect=download),
                patch.object(clip_pipeline, "_compliance_drawtext", return_value=[]),
                patch.object(clip_pipeline, "_ffmpeg_bin", return_value="ffmpeg"),
                patch.object(clip_pipeline.subprocess, "run", side_effect=cut),
                patch.object(clip_pipeline.campaign_compliance, "validate_clip", return_value=([], [])),
            ):
                result = clip_pipeline.make_clip(
                    {"brand": "Test"},
                    {"video_id": "v1", "title": "Title", "url": "https://example.com/v"},
                )
            self.assertIsNotNone(result)
            self.assertEqual(commands["cookie_data"], "cookie-data")
            self.assertEqual(commands["cookie_mode"], 0o600)
            self.assertFalse(os.path.exists(commands["cookie_path"]))
            download_cmd = commands["download"]
            self.assertEqual(
                download_cmd[download_cmd.index("--download-sections") + 1],
                "*00:00:00-00:02:15",
            )
            self.assertIn("height<=1080", download_cmd[download_cmd.index("-f") + 1])
            cut_cmd = commands["cut"]
            self.assertEqual(cut_cmd[cut_cmd.index("-crf") + 1], "18")
            self.assertEqual(cut_cmd[cut_cmd.index("-preset") + 1], "fast")
            video_filter = cut_cmd[cut_cmd.index("-vf") + 1]
            self.assertIn("flags=lanczos", video_filter)
            self.assertNotIn("crop=", video_filter)
            self.assertIn("pad=1080:1920", video_filter)
            self.assertIn("setsar=1", video_filter)
        self.assertEqual(
            clip_pipeline._download_section({"clip_start": "00:01:00", "clip_end": "00:02:00"}),
            "00:01:00-00:02:00",
        )

    def test_clip_qa_rejects_one_second_video(self):
        with tempfile.TemporaryDirectory() as tmp:
            caption_path = os.path.join(tmp, "caption.txt")
            with open(caption_path, "w", encoding="utf-8") as handle:
                handle.write("#ad\nhello")
            probe = subprocess.CompletedProcess(
                [],
                0,
                stdout=json.dumps({
                    "streams": [{"width": 1080, "height": 1920, "duration": "1.02", "sample_aspect_ratio": "1:1"}],
                    "format": {"duration": "1.02"},
                }),
                stderr="",
            )
            with patch("campaign_compliance.subprocess.run", return_value=probe):
                errors, _ = campaign_compliance.validate_clip({}, "clip.mp4", caption_path)
        self.assertTrue(any("duration" in error for error in errors))

    def test_clip_qa_accepts_full_length_video(self):
        with tempfile.TemporaryDirectory() as tmp:
            caption_path = os.path.join(tmp, "caption.txt")
            with open(caption_path, "w", encoding="utf-8") as handle:
                handle.write("#ad\nhello")
            probe = subprocess.CompletedProcess(
                [],
                0,
                stdout=json.dumps({
                    "streams": [{"width": 1080, "height": 1920, "duration": "60.02", "sample_aspect_ratio": "1:1"}],
                    "format": {"duration": "60.02"},
                }),
                stderr="",
            )
            with patch("campaign_compliance.subprocess.run", return_value=probe):
                errors, _ = campaign_compliance.validate_clip({}, "clip.mp4", caption_path)
        self.assertEqual(errors, [])

    def test_clip_qa_rejects_non_square_sar(self):
        with tempfile.TemporaryDirectory() as tmp:
            caption_path = os.path.join(tmp, "caption.txt")
            with open(caption_path, "w", encoding="utf-8") as handle:
                handle.write("#ad\nhello")
            probe = subprocess.CompletedProcess(
                [],
                0,
                stdout=json.dumps({
                    "streams": [{
                        "width": 1080,
                        "height": 1920,
                        "duration": "60.02",
                        "sample_aspect_ratio": "4095:4096",
                    }],
                    "format": {"duration": "60.02"},
                }),
                stderr="",
            )
            with patch("campaign_compliance.subprocess.run", return_value=probe):
                errors, _ = campaign_compliance.validate_clip({}, "clip.mp4", caption_path)
        self.assertTrue(any("SAR" in error for error in errors))

    def test_clip_qa_rejects_short_clip(self):
        with tempfile.TemporaryDirectory() as tmp:
            caption_path = os.path.join(tmp, "caption.txt")
            with open(caption_path, "w", encoding="utf-8") as handle:
                handle.write("#ad\nhello")
            probe = subprocess.CompletedProcess(
                [],
                0,
                stdout=json.dumps({
                    "streams": [{
                        "width": 1080,
                        "height": 1920,
                        "duration": "19.02",
                        "sample_aspect_ratio": "1:1",
                    }],
                    "format": {"duration": "19.02"},
                }),
                stderr="",
            )
            with patch("campaign_compliance.subprocess.run", return_value=probe):
                errors, _ = campaign_compliance.validate_clip({}, "clip.mp4", caption_path)
        self.assertTrue(any("duration" in error for error in errors))

    def test_invalid_ready_clip_is_skipped_and_retried_without_reposting(self):
        manifest = [
            {"campaign": "Brand", "video_id": "bad", "status": "ready_to_post"},
            {"campaign": "Brand", "video_id": "good", "status": "ready_to_post"},
            {"campaign": "Brand", "video_id": "posted", "status": "posted"},
        ]
        videos = [
            {"campaign": "Brand", "video_id": video_id, "title": video_id, "url": "https://example.com/v"}
            for video_id in ("bad", "good", "posted")
        ]
        with (
            patch.object(clip_pipeline, "_load_manifest", return_value=manifest),
            patch.object(
                clip_pipeline,
                "_clip_entry_errors",
                side_effect=lambda entry: ["duration"] if entry["video_id"] == "bad" else [],
            ),
            patch.object(clip_pipeline, "_recent_failures", return_value=set()),
            patch("campaign_radar.eligible_joined_campaigns", return_value=[{"brand": "Brand"}]),
            patch("source_capture.ready_videos", return_value=videos),
        ):
            targets = clip_pipeline.targets()
            ready = clip_pipeline.ready_clips()
        self.assertEqual([target["video"]["video_id"] for target in targets], ["bad"])
        self.assertEqual([clip["video_id"] for clip in ready], ["good"])

    def test_youtube_cookie_cooldown_skips_youtube_until_credentials(self):
        with tempfile.TemporaryDirectory() as tmp:
            campaign = {"brand": "Test Brand"}
            videos = [
                {"campaign": "Test Brand", "video_id": "yt", "title": "YT", "url": "https://www.youtube.com/watch?v=yt"},
                {"campaign": "Test Brand", "video_id": "tt", "title": "TT", "url": "https://www.tiktok.com/@x/video/1"},
            ]
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "manifest.jsonl")),
                patch.object(clip_pipeline.config, "YOUTUBE_COOKIES", ""),
            ):
                clip_pipeline._record_failure(
                    "old",
                    "cookies required",
                    source=clip_pipeline._youtube_source("https://www.youtube.com/watch?v=old"),
                )
                with (
                    patch("campaign_radar.eligible_joined_campaigns", return_value=[campaign]),
                    patch("source_capture.ready_videos", return_value=videos),
                ):
                    targets = clip_pipeline.targets()
                    self.assertEqual([target["video"]["video_id"] for target in targets], ["tt"])
                    with patch.object(clip_pipeline.config, "YOUTUBE_COOKIES", "configured"):
                        targets = clip_pipeline.targets()
                    self.assertEqual([target["video"]["video_id"] for target in targets], ["yt", "tt"])

    def test_recent_instagram_failure_skips_until_cooldown(self):
        source = "https://www.instagram.com/test.user"
        with tempfile.TemporaryDirectory() as tmp:
            videos_path = os.path.join(tmp, "videos.jsonl")
            entry = {
                "ts": datetime.now(timezone.utc).isoformat(),
                "campaign": "Test Brand",
                "source": source,
                "kind": "instagram",
                "status": "unresolved",
            }
            with open(videos_path, "w", encoding="utf-8") as handle:
                handle.write(json.dumps(entry) + "\n")
            client = FakeAsyncClient()
            with (
                patch.object(source_capture, "STATE_DIR", tmp),
                patch.object(source_capture, "VIDEOS_PATH", videos_path),
                patch.object(source_capture, "STATE_PATH", os.path.join(tmp, "state.json")),
                patch.object(source_capture, "RULES_DIR", os.path.join(tmp, "rules")),
                patch.object(source_capture, "_campaign_sources", return_value=[("Test Brand", source)]),
                patch.object(source_capture, "_campaign_twitch_handles", return_value=[]),
                patch.object(source_capture, "_youtube_search_candidates", return_value=[]),
                patch.object(source_capture, "_anything_instagram", new=AsyncMock(return_value=([], "HTTP 429"))) as capture,
                patch.object(source_capture, "_record"),
                patch("httpx.AsyncClient", return_value=client),
            ):
                first = asyncio.run(source_capture.run_once())
                capture.assert_not_awaited()
                entry["ts"] = (datetime.now(timezone.utc) - timedelta(hours=7)).isoformat()
                with open(videos_path, "w", encoding="utf-8") as handle:
                    handle.write(json.dumps(entry) + "\n")
                capture.reset_mock()
                asyncio.run(source_capture.run_once())
                capture.assert_awaited_once_with(source)
            self.assertEqual(first["new_videos"], 0)


    def test_source_cookies_platform_selection(self):
        with (
            patch.object(clip_pipeline.config, "YOUTUBE_COOKIES", "yt-data"),
            patch.object(clip_pipeline.config, "INSTAGRAM_COOKIES", "ig-data"),
        ):
            self.assertEqual(clip_pipeline._source_cookies("https://www.youtube.com/watch?v=x"), "yt-data")
            self.assertEqual(clip_pipeline._source_cookies("https://youtu.be/x"), "yt-data")
            self.assertEqual(clip_pipeline._source_cookies("https://www.instagram.com/p/abc/"), "ig-data")
            self.assertEqual(clip_pipeline._source_cookies("https://www.twitch.tv/videos/1"), "yt-data")

    def test_instagram_cookie_fallback_parses_yt_dlp(self):
        fake = subprocess.CompletedProcess(
            args=[], returncode=0,
            stdout="abc|First post|https://www.instagram.com/p/abc/\ndef|Second post|\n",
            stderr="",
        )
        with (
            patch("anything_api.call", new=AsyncMock(return_value={"ok": False, "reason": "HTTP 429"})),
            patch.object(source_capture.config, "INSTAGRAM_COOKIES", "ig-data"),
            patch.object(source_capture.subprocess, "run", return_value=fake) as run,
        ):
            videos, err = asyncio.run(source_capture._anything_instagram("https://www.instagram.com/test.user"))
        self.assertEqual(err, "")
        self.assertEqual([v["video_id"] for v in videos], ["abc", "def"])
        self.assertEqual(videos[1]["url"], "https://www.instagram.com/p/def/")
        self.assertTrue(all(v["kind"] == "instagram" for v in videos))
        self.assertIn("--cookies", run.call_args[0][0])

    def test_instagram_cookie_fallback_without_cookies_returns_reason(self):
        with (
            patch("anything_api.call", new=AsyncMock(return_value={"ok": False, "reason": "HTTP 429"})),
            patch.object(source_capture.config, "INSTAGRAM_COOKIES", ""),
            patch.object(source_capture.subprocess, "run") as run,
        ):
            videos, err = asyncio.run(source_capture._anything_instagram("https://www.instagram.com/test.user"))
        self.assertEqual(videos, [])
        self.assertEqual(err, "HTTP 429")
        run.assert_not_called()


    def test_piped_stream_url_picks_best_combined_mp4(self):
        payload = {"videoStreams": [
            {"url": "http://x/2160.mp4", "mimeType": "video/mp4", "quality": "2160p", "videoOnly": False},
            {"url": "http://x/1080.mp4", "mimeType": "video/mp4", "quality": "1080p", "videoOnly": False},
            {"url": "http://x/720.mp4", "mimeType": "video/mp4", "quality": "720p", "videoOnly": False},
            {"url": "http://x/vonly.mp4", "mimeType": "video/mp4", "quality": "1080p", "videoOnly": True},
            {"url": "http://x/clip.webm", "mimeType": "video/webm", "quality": "1080p", "videoOnly": False},
        ]}
        self.assertEqual(clip_pipeline._piped_stream_url(payload), "http://x/1080.mp4")

    def test_piped_download_falls_back_across_instances(self):
        payload = {"videoStreams": [{"url": "http://x/720.mp4", "mimeType": "video/mp4", "quality": "720p", "videoOnly": False}]}
        fake_response = MagicMock(status_code=200)
        fake_response.json.return_value = payload
        stream_response = MagicMock(status_code=200)
        stream_response.iter_bytes.return_value = [b"x" * 20000]
        stream_ctx = MagicMock()
        stream_ctx.__enter__.return_value = stream_response
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(clip_pipeline, "_piped_instances", return_value=["bad.instance", "good.instance"]),
            patch.object(clip_pipeline.httpx, "get", side_effect=[Exception("down"), fake_response]) as get_mock,
            patch.object(clip_pipeline.httpx, "stream", return_value=stream_ctx),
        ):
            target = os.path.join(tmp, "dl.mp4")
            ok = clip_pipeline._piped_download({"url": "https://www.youtube.com/watch?v=abc12345"}, target)
            self.assertTrue(ok)
            self.assertTrue(os.path.exists(target))
            self.assertEqual(get_mock.call_count, 2)

    def test_unavailable_video_does_not_trigger_cookie_retry(self):
        result = subprocess.CompletedProcess(
            [], 1, stdout="", stderr="exporting-youtube-cookies\nVideo unavailable. This content isn’t available."
        )
        self.assertFalse(clip_pipeline._cookie_related_failure(result))

    def test_youtube_cookie_failure_retries_public_download_before_piped(self):
        with tempfile.TemporaryDirectory() as tmp:
            commands = []

            def download(cmd, **kwargs):
                commands.append(cmd)
                if len(commands) == 1:
                    return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="exporting-youtube-cookies")
                with open(cmd[cmd.index("-o") + 1], "wb") as handle:
                    handle.write(b"public-video")
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            def cut(cmd, **kwargs):
                with open(cmd[-1], "wb") as handle:
                    handle.write(b"clip")
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            with (
                patch.object(clip_pipeline, "CLIPS_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "manifest.jsonl")),
                patch.object(clip_pipeline.config, "YOUTUBE_COOKIES", "cookie-data"),
                patch.object(clip_pipeline, "_run_yt_dlp", side_effect=download),
                patch.object(clip_pipeline, "_piped_download") as piped,
                patch.object(clip_pipeline, "_compliance_drawtext", return_value=[]),
                patch.object(clip_pipeline, "_ffmpeg_bin", return_value="ffmpeg"),
                patch.object(clip_pipeline.subprocess, "run", side_effect=cut),
                patch.object(clip_pipeline.campaign_compliance, "validate_clip", return_value=([], [])),
            ):
                result = clip_pipeline.make_clip(
                    {"brand": "Test"},
                    {"video_id": "public1", "title": "T", "url": "https://www.youtube.com/watch?v=public1"},
                )
            self.assertIsNotNone(result)
            self.assertEqual(len(commands), 2)
            self.assertIn("--cookies", commands[0])
            self.assertNotIn("--cookies", commands[1])
            piped.assert_not_called()

    def test_make_clip_falls_back_to_piped_when_yt_dlp_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            def fake_piped(video, target):
                with open(target, "wb") as handle:
                    handle.write(b"full-video")
                return True

            commands = {}

            def cut(cmd, **kwargs):
                commands["cut"] = cmd
                with open(cmd[-1], "wb") as handle:
                    handle.write(b"clip")
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            with (
                patch.object(clip_pipeline, "CLIPS_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "manifest.jsonl")),
                patch.object(clip_pipeline, "_run_yt_dlp", return_value=subprocess.CompletedProcess([], 1, stdout="", stderr="cookie error")),
                patch.object(clip_pipeline, "_piped_download", side_effect=fake_piped) as piped,
                patch.object(clip_pipeline, "_compliance_drawtext", return_value=[]),
                patch.object(clip_pipeline, "_ffmpeg_bin", return_value="ffmpeg"),
                patch.object(clip_pipeline.subprocess, "run", side_effect=cut),
                patch.object(clip_pipeline.campaign_compliance, "validate_clip", return_value=([], [])),
            ):
                result = clip_pipeline.make_clip(
                    {"brand": "Test"},
                    {"video_id": "pv1", "title": "T", "url": "https://www.youtube.com/watch?v=pv1", "clip_start": "00:01:00", "clip_end": "00:01:15"},
                )
            self.assertIsNotNone(result)
            piped.assert_called_once()
            self.assertIn("-ss", commands["cut"])
            self.assertEqual(commands["cut"][commands["cut"].index("-ss") + 1], "00:01:00")


    def test_purge_failures_removes_video(self):
        with tempfile.TemporaryDirectory() as tmp:
            failures = os.path.join(tmp, "failures.jsonl")
            with open(failures, "w", encoding="utf-8") as handle:
                handle.write(json.dumps({"video_id": "v1", "reason": "cookie error", "ts": "2026-01-01T00:00:00+00:00"}) + "\n")
                handle.write(json.dumps({"video_id": "v2", "reason": "other", "ts": "2026-01-01T00:00:00+00:00"}) + "\n")
            with patch.object(clip_pipeline, "_failures_path", return_value=failures):
                clip_pipeline._purge_failures("v1")
                remaining = clip_pipeline._load_failures()
            self.assertEqual([e["video_id"] for e in remaining], ["v2"])

    def test_recent_failures_ignores_cookie_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            failures = os.path.join(tmp, "failures.jsonl")
            now = datetime.now(timezone.utc).isoformat()
            with open(failures, "w", encoding="utf-8") as handle:
                handle.write(json.dumps({"video_id": "yt1", "reason": "Sign in to confirm you're not a bot — exporting youtube cookies", "ts": now}) + "\n")
                handle.write(json.dumps({"video_id": "other1", "reason": "ffmpeg cut fail", "ts": now}) + "\n")
            with patch.object(clip_pipeline, "_failures_path", return_value=failures):
                failed = clip_pipeline._recent_failures()
            self.assertNotIn("yt1", failed)
            self.assertIn("other1", failed)

    def test_run_once_prioritizes_campaign_without_clips(self):
        with tempfile.TemporaryDirectory() as tmp:
            targets = [
                {"campaign": {"brand": "Reach"}, "video": {"video_id": "newreach", "url": "https://www.tiktok.com/@x/video/1"}},
                {"campaign": {"brand": "Clip Farm"}, "video": {"video_id": "farm1", "url": "https://www.youtube.com/watch?v=farm1"}},
            ]
            manifest_rows = [{"campaign": "Reach", "video_id": "old", "status": "ready_to_post"}]
            called = []

            def fake_make(campaign, video, _team_retry=False):
                called.append(campaign["brand"])
                return {"out": os.path.join(tmp, "c.mp4"), "caption": os.path.join(tmp, "c.txt"), "cached": False, "warnings": []}

            with (
                patch.object(clip_pipeline, "targets", return_value=targets),
                patch.object(clip_pipeline, "_load_manifest", return_value=manifest_rows),
                patch.object(clip_pipeline, "make_clip", side_effect=fake_make),
                patch.object(clip_pipeline, "_upsert_manifest"),
            ):
                clip_pipeline.run_once()
            self.assertEqual(called[0], "Clip Farm")


if __name__ == "__main__":
    unittest.main()

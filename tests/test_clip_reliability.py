import json
import os
import subprocess
import tempfile
import unittest
from collections import Counter
from unittest.mock import patch

import clip_pipeline
import source_capture


class ClipReliabilityTest(unittest.TestCase):
    def test_ready_videos_none_returns_all_ready_entries(self):
        rows = [
            {"status": "ready", "video_id": "new", "url": "https://example.com/new"},
            {"status": "ready", "video_id": "old", "url": "https://example.com/old"},
            {"status": "unresolved", "video_id": "skip", "url": "https://example.com/skip"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "videos.jsonl")
            with open(path, "w", encoding="utf-8") as handle:
                for row in rows:
                    handle.write(json.dumps(row) + "\n")
            with patch.object(source_capture, "VIDEOS_PATH", path):
                self.assertEqual(len(source_capture.ready_videos(limit=None)), 2)
                self.assertEqual(len(source_capture.ready_videos(limit=1)), 1)

    def test_targets_does_not_truncate_older_campaigns(self):
        campaigns = [{"brand": "Reach"}, {"brand": "ArthurTV"}]
        videos = [
            {"campaign": "Reach", "video_id": "new", "url": "https://www.tiktok.com/@x/video/1"},
            {"campaign": "ArthurTV", "video_id": "old", "url": "https://www.youtube.com/watch?v=old"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "manifest.jsonl")),
                patch("campaign_radar.eligible_joined_campaigns", return_value=campaigns),
                patch("source_capture.ready_videos", return_value=videos) as ready,
                patch.object(clip_pipeline, "_recent_failures", return_value=set()),
            ):
                result = clip_pipeline.targets()
        ready.assert_called_once_with(limit=None)
        self.assertEqual({target["video"]["video_id"] for target in result}, {"new", "old"})

    def test_campaign_fair_order_rotates_and_prioritizes_zero_clip_campaigns(self):
        targets = [
            {"campaign": {"brand": "Reach"}, "video": {"video_id": "r1"}},
            {"campaign": {"brand": "Reach"}, "video": {"video_id": "r2"}},
            {"campaign": {"brand": "Clip Farm"}, "video": {"video_id": "f1"}},
            {"campaign": {"brand": "Clip Farm"}, "video": {"video_id": "f2"}},
            {"campaign": {"brand": "ArthurTV"}, "video": {"video_id": "a1"}},
        ]
        counts = Counter({"Reach": 2})
        first = clip_pipeline._campaign_fair_targets(targets, counts, 0)
        second = clip_pipeline._campaign_fair_targets(targets, counts, 1)
        first_brands = [target["campaign"]["brand"] for target in first[:3]]
        second_brands = [target["campaign"]["brand"] for target in second[:3]]
        self.assertEqual(set(first_brands), {"Reach", "Clip Farm", "ArthurTV"})
        self.assertEqual(set(second_brands), {"Reach", "Clip Farm", "ArthurTV"})
        self.assertNotEqual(first_brands, second_brands)
        self.assertEqual(first_brands[-1], "Reach")

    def test_youtube_cookie_failure_retries_without_cookies(self):
        with tempfile.TemporaryDirectory() as tmp:
            commands = []

            def download(cmd, **kwargs):
                commands.append(cmd)
                if len(commands) == 1:
                    return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="cookie error")
                output = cmd[cmd.index("-o") + 1]
                with open(output, "wb") as handle:
                    handle.write(b"video")
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            def cut(cmd, **kwargs):
                with open(cmd[-1], "wb") as handle:
                    handle.write(b"clip")
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

            with (
                patch.object(clip_pipeline, "CLIPS_DIR", tmp),
                patch.object(clip_pipeline.config, "YOUTUBE_COOKIES", "yt-data"),
                patch.object(clip_pipeline, "_run_yt_dlp", side_effect=download),
                patch.object(clip_pipeline, "_piped_download") as piped,
                patch.object(clip_pipeline, "_compliance_drawtext", return_value=[]),
                patch.object(clip_pipeline, "_ffmpeg_bin", return_value="ffmpeg"),
                patch.object(clip_pipeline.subprocess, "run", side_effect=cut),
                patch.object(clip_pipeline.campaign_compliance, "validate_clip", return_value=([], [])),
                patch.object(clip_pipeline, "_purge_failures"),
            ):
                result = clip_pipeline.make_clip(
                    {"brand": "Test"},
                    {"video_id": "no-cookie-test", "title": "Title", "url": "https://www.youtube.com/watch?v=no-cookie-test"},
                )
            self.assertIsNotNone(result)
            self.assertEqual(len(commands), 2)
            self.assertIn("--cookies", commands[0])
            self.assertNotIn("--cookies", commands[1])
            piped.assert_not_called()


if __name__ == "__main__":
    unittest.main()

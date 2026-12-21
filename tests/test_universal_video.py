import asyncio
import json
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import source_capture
import universal_video


class FakeAsyncClient:
    def __init__(self, *args, **kwargs):
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False


class UniversalVideoTest(unittest.TestCase):
    def test_probe_parses_public_video_metadata(self):
        output = "vimeo123\tVimeo Video\t20260101\thttps://vimeo.com/12345\n"
        with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, stdout=output, stderr="")) as run:
            result = universal_video.probe_video_url("https://vimeo.com/12345")
        self.assertEqual(result["video_id"], "vimeo123")
        self.assertEqual(result["kind"], "universal")
        self.assertEqual(result["url"], "https://vimeo.com/12345")
        self.assertIn("--skip-download", run.call_args.args[0])

    def test_probe_skips_unsupported_domain(self):
        with patch("subprocess.run") as run:
            result = universal_video.probe_video_url("https://example.com/video")
        self.assertIsNone(result)
        run.assert_not_called()

    def test_source_capture_uses_universal_probe(self):
        video = {
            "video_id": "vimeo123",
            "title": "Vimeo Video",
            "published": "20260101",
            "url": "https://vimeo.com/12345",
            "kind": "universal",
        }
        with tempfile.TemporaryDirectory() as tmp:
            videos_path = os.path.join(tmp, "videos.jsonl")
            with (
                patch.object(source_capture, "STATE_DIR", tmp),
                patch.object(source_capture, "VIDEOS_PATH", videos_path),
                patch.object(source_capture, "STATE_PATH", os.path.join(tmp, "state.json")),
                patch.object(source_capture, "RULES_DIR", os.path.join(tmp, "rules")),
                patch.object(source_capture, "_campaign_sources", return_value=[("Test Brand", "https://vimeo.com/12345")]),
                patch.object(source_capture, "_campaign_twitch_handles", return_value=[]),
                patch.object(source_capture, "_youtube_search_candidates", return_value=[]),
                patch("universal_video.probe_video_url", return_value=video),
                patch.object(source_capture, "_record"),
                patch("httpx.AsyncClient", FakeAsyncClient),
            ):
                state = asyncio.run(source_capture.run_once())
            self.assertEqual(state["new_videos"], 1)
            with open(videos_path, encoding="utf-8") as handle:
                entries = [json.loads(line) for line in handle if line.strip()]
            self.assertEqual(entries[0]["kind"], "universal")
            self.assertEqual(entries[0]["campaign"], "Test Brand")


if __name__ == "__main__":
    unittest.main()

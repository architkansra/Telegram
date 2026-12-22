import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

import clip_pipeline


class ClipPipelineTest(unittest.TestCase):
    def test_preferred_brand_run_does_not_overwrite_global_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            state_path = os.path.join(tmp, "state.json")
            original = {"targets": 45, "made": 1, "details": ["global"]}
            with open(state_path, "w", encoding="utf-8") as handle:
                json.dump(original, handle)
            campaign = {"brand": "Test Brand"}
            video = {"video_id": "v1", "title": "Video", "url": "https://example.com/v1"}
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "manifest.jsonl")),
                patch.object(clip_pipeline, "targets", return_value=[{"campaign": campaign, "video": video}]),
                patch.object(clip_pipeline, "make_clip", return_value=None),
            ):
                result = clip_pipeline.run_once(max_clips=1, preferred_brand="Test Brand")
            self.assertEqual(result["targets"], 1)
            self.assertEqual(result["made"], 0)
            with open(state_path, encoding="utf-8") as handle:
                self.assertEqual(json.load(handle), original)

    def test_targets_skip_recent_download_failures(self):
        with tempfile.TemporaryDirectory() as tmp:
            failures_path = os.path.join(tmp, "failures.jsonl")
            with open(failures_path, "w", encoding="utf-8") as handle:
                handle.write(json.dumps({
                    "video_id": "bad1",
                    "reason": "download fail",
                    "ts": datetime.now(timezone.utc).isoformat(),
                }) + "\n")
            campaign = {"brand": "Test Brand"}
            videos = [
                {"campaign": "Test Brand", "video_id": "bad1", "title": "Bad", "url": "https://example.com/bad1"},
                {"campaign": "Test Brand", "video_id": "good1", "title": "Good", "url": "https://example.com/good1"},
            ]
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "manifest.jsonl")),
                patch("campaign_radar.eligible_joined_campaigns", return_value=[campaign]),
                patch("source_capture.ready_videos", return_value=videos),
            ):
                targets = clip_pipeline.targets()
            self.assertEqual([target["video"]["video_id"] for target in targets], ["good1"])


if __name__ == "__main__":
    unittest.main()

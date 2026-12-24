import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from unittest.mock import Mock, patch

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

    def test_clip_entry_errors_backfills_campaign_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "clip.mp4")
            caption = os.path.join(tmp, "caption.txt")
            with open(out, "wb") as handle:
                handle.write(b"clip")
            with open(caption, "w", encoding="utf-8") as handle:
                handle.write("#ad\nhttps://rules.example\n")
            entry = {
                "campaign": "Test Brand",
                "video_id": "v1",
                "out": out,
                "caption": caption,
                "rules": "Rules https://rules.example",
                "join_url": "https://join.example",
            }
            current = {
                "brand": "Test Brand",
                "sources": ["https://rules.example"],
                "join_url": "https://join.example",
                "rules": "Rules https://rules.example",
                "description": "",
            }
            with patch("campaign_radar.eligible_joined_campaigns", return_value=[current]):
                self.assertEqual(clip_pipeline._clip_entry_errors(entry), [])

    def test_run_once_skips_cached_manifest_entry_and_saves_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest_path = os.path.join(tmp, "manifest.jsonl")
            with open(manifest_path, "w", encoding="utf-8") as handle:
                handle.write(json.dumps({
                    "campaign": "Test Brand",
                    "video_id": "v1",
                    "status": "ready_to_post",
                }) + "\n")
            campaign = {
                "brand": "Test Brand",
                "title": "Campaign",
                "rules": "",
                "description": "",
                "join_url": "",
                "sources": ["https://source.example"],
                "rate": "1",
                "score": 5,
                "platforms": [],
            }
            videos = [
                {"video_id": "v1", "title": "Old", "url": "https://example.com/v1"},
                {"video_id": "v2", "title": "New", "url": "https://example.com/v2"},
            ]

            def fake_make_clip(camp, video):
                if video["video_id"] == "v1":
                    return {"out": "old.mp4", "caption": "old.txt", "cached": True}
                return {"out": "new.mp4", "caption": "new.txt", "cached": False}

            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", manifest_path),
                patch.object(clip_pipeline, "_clip_entry_errors", return_value=[]),
                patch.object(clip_pipeline, "targets", return_value=[
                    {"campaign": campaign, "video": video} for video in videos
                ]),
                patch.object(clip_pipeline, "make_clip", side_effect=fake_make_clip),
                patch.object(clip_pipeline.errorbox, "record_event"),
                patch("router.send_lane"),
            ):
                result = clip_pipeline.run_once(max_clips=1)
            with open(manifest_path, encoding="utf-8") as handle:
                rows = [json.loads(line) for line in handle if line.strip()]
            self.assertEqual(result["made"], 1)
            self.assertEqual(result["attempts"], 2)
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[-1]["video_id"], "v2")
            self.assertEqual(rows[-1]["sources"], ["https://source.example"])

    def test_run_once_bounds_failed_attempts(self):
        with tempfile.TemporaryDirectory() as tmp:
            campaign = {"brand": "Test Brand"}
            targets = [
                {"campaign": campaign, "video": {"video_id": f"v{index}", "title": str(index)}}
                for index in range(5)
            ]
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", os.path.join(tmp, "manifest.jsonl")),
                patch.object(clip_pipeline, "targets", return_value=targets),
                patch.object(clip_pipeline, "make_clip", return_value=None) as make_clip,
            ):
                result = clip_pipeline.run_once(max_clips=1, max_attempts=2)
            self.assertEqual(result["attempts"], 2)
            self.assertEqual(make_clip.call_count, 2)


    def test_run_once_cached_entry_with_errors_does_not_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest_path = os.path.join(tmp, "manifest.jsonl")
            with open(manifest_path, "w", encoding="utf-8") as handle:
                handle.write(json.dumps({
                    "campaign": "Test Brand",
                    "video_id": "v1",
                    "status": "ready_to_post",
                }) + "\n")
            campaign = {"brand": "Test Brand"}
            video = {"video_id": "v1", "title": "Old", "url": "https://example.com/v1"}
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", manifest_path),
                patch.object(clip_pipeline, "_clip_entry_errors", return_value=["clip file missing"]),
                patch.object(clip_pipeline, "targets", return_value=[{"campaign": campaign, "video": video}]),
                patch.object(clip_pipeline, "make_clip", return_value={"out": "old.mp4", "caption": "old.txt", "cached": True}),
                patch.object(clip_pipeline.errorbox, "record_event"),
                patch("router.send_lane"),
            ):
                result = clip_pipeline.run_once(max_clips=1)
            with open(manifest_path, encoding="utf-8") as handle:
                rows = [json.loads(line) for line in handle if line.strip()]
            self.assertEqual(result["made"], 0)
            self.assertEqual(len(rows), 1)

    def test_run_once_reclip_updates_existing_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest_path = os.path.join(tmp, "manifest.jsonl")
            with open(manifest_path, "w", encoding="utf-8") as handle:
                handle.write(json.dumps({
                    "campaign": "Test Brand",
                    "video_id": "v1",
                    "status": "ready_to_post",
                    "out": "old.mp4",
                    "caption": "old.txt",
                }) + "\n")
            campaign = {"brand": "Test Brand"}
            video = {"video_id": "v1", "title": "Old", "url": "https://example.com/v1"}
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", manifest_path),
                patch.object(clip_pipeline, "_clip_entry_errors", return_value=["clip file missing"]),
                patch.object(clip_pipeline, "targets", return_value=[{"campaign": campaign, "video": video}]),
                patch.object(clip_pipeline, "make_clip", return_value={"out": "new.mp4", "caption": "new.txt", "cached": False}),
                patch.object(clip_pipeline.errorbox, "record_event"),
                patch("router.send_lane"),
            ):
                result = clip_pipeline.run_once(max_clips=1)
            with open(manifest_path, encoding="utf-8") as handle:
                rows = [json.loads(line) for line in handle if line.strip()]
            self.assertEqual(result["made"], 1)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["out"], "new.mp4")
            self.assertEqual(rows[0]["caption"], "new.txt")

    def test_improved_clip_uses_glitch_filter(self):
        with tempfile.TemporaryDirectory() as tmp:
            commands = []
            campaign = {"brand": "Test Brand", "rules": "", "description": ""}
            video = {"video_id": "improved-1", "title": "Improved", "url": "https://example.com/v1"}

            def fake_download(cmd):
                output = cmd[cmd.index("-o") + 1]
                with open(output, "wb") as handle:
                    handle.write(b"video")
                return Mock(returncode=0, stderr="")

            def fake_cut(cmd, **kwargs):
                commands.append(cmd)
                with open(cmd[-1], "wb") as handle:
                    handle.write(b"clip")
                return Mock(returncode=0, stderr="")

            with (
                patch.object(clip_pipeline, "CLIPS_DIR", os.path.join(tmp, "clips")),
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "_compliance_drawtext", return_value=[]),
                patch.object(clip_pipeline, "_cookie_args", return_value=([], "")),
                patch.object(clip_pipeline, "_run_yt_dlp", side_effect=fake_download),
                patch.object(clip_pipeline.subprocess, "run", side_effect=fake_cut),
                patch.object(clip_pipeline.campaign_compliance, "validate_caption", return_value=[]),
                patch.object(clip_pipeline.campaign_compliance, "caption_extras", return_value=[]),
                patch.object(clip_pipeline.campaign_compliance, "validate_clip", return_value=([], [])),
                patch.object(clip_pipeline, "_purge_failures"),
            ):
                result = clip_pipeline.make_clip(campaign, video, improved=True)
            self.assertIsNotNone(result)
            video_filter = commands[0][commands[0].index("-vf") + 1]
            self.assertTrue(video_filter.startswith("deinterlace,hqdn3d,"))


if __name__ == "__main__":
    unittest.main()

import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta
from unittest.mock import AsyncMock, Mock, patch

import campaign_alarm
import clip_pipeline
import posting_schedule


NOW = datetime(2026, 12, 24, 15, 0, tzinfo=posting_schedule.IST)


def campaign(cid="camp-1", brand="Reach"):
    return {
        "id": cid,
        "brand": brand,
        "join_url": f"https://campaign.example/{cid}",
        "availability": "available",
    }


def clip(camp=None):
    camp = camp or campaign()
    return {
        "campaign": camp["brand"],
        "video_id": "video-1",
        "title": "Test video",
        "out": "drafts/clips/reach/video-1.mp4",
        "caption": "drafts/clips/reach/video-1.txt",
        "join_url": camp["join_url"],
        "platforms": ["instagram", "youtube"],
        "status": "ready_to_post",
    }


class PostingScheduleTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state_path = os.path.join(self.tmp.name, "posting_schedule.json")
        self.patchers = [
            patch.object(posting_schedule, "SCHEDULE_PATH", self.state_path),
            patch.object(posting_schedule.config, "STATE_DIR", self.tmp.name),
            patch.object(posting_schedule, "instant_commit", new=AsyncMock(return_value=True)),
            patch.object(posting_schedule, "_now_ist", return_value=NOW),
        ]
        for patcher in self.patchers:
            patcher.start()

    def tearDown(self):
        for patcher in reversed(self.patchers):
            patcher.stop()
        self.tmp.cleanup()

    def write_state(self, state):
        with open(self.state_path, "w", encoding="utf-8") as handle:
            json.dump(state, handle)

    def read_state(self):
        with open(self.state_path, encoding="utf-8") as handle:
            return json.load(handle)

    def base_state(self):
        return {
            "day": "2026-12-24",
            "pointer": 0,
            "queue_len": 1,
            "posted_today": {},
            "failed_campaigns": {},
            "pending_approval": None,
        }

    def pending_state(self, camp=None, video=None):
        camp = camp or campaign()
        video = video or clip(camp)
        state = self.base_state()
        state["pending_approval"] = {
            "id": "clip-test",
            "campaign_key": camp["id"],
            "campaign": camp["brand"],
            "campaign_data": camp,
            "clip": video,
            "created_at": NOW.isoformat(),
            "card_sent": True,
            "approved": False,
        }
        return state

    async def test_tick_requests_approval_without_posting(self):
        camp = campaign()
        self.write_state(self.base_state())
        with (
            patch.object(posting_schedule, "_queue", return_value=[camp]),
            patch.object(posting_schedule, "_ready_clip_for_campaign", return_value=clip(camp)),
            patch.object(posting_schedule, "_send_approval_card", new=AsyncMock(return_value=True)),
            patch.object(posting_schedule, "_post_campaign_clip", new=AsyncMock()) as post,
        ):
            result = await posting_schedule.tick()
        self.assertEqual(result["action"], "approval_requested")
        post.assert_not_awaited()
        self.assertIsNotNone(self.read_state()["pending_approval"])
        self.assertFalse(self.read_state()["pending_approval"]["approved"])

    async def test_yes_callback_publishes_approved_clip(self):
        camp = campaign()
        self.write_state(self.pending_state(camp))
        posted = {
            "posted": True,
            "platforms": "instagram",
            "links": {"instagram": "https://post.example/1"},
            "join_url": camp["join_url"],
            "quality_check_url": camp["join_url"],
        }
        with (
            patch.object(posting_schedule, "_post_campaign_clip", new=AsyncMock(return_value=posted)) as publish,
            patch.object(posting_schedule, "_send_text", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule.handle_callback(
                "clipapprove", "clip-test", owner_verified=True
            )
        self.assertTrue(result["posted"])
        self.assertTrue(publish.await_args.kwargs["approved"])
        state = self.read_state()
        self.assertIsNone(state["pending_approval"])
        self.assertIn(camp["id"], state["posted_today"])
        self.assertIsNotNone(state["last_post_at"])

    async def test_approval_card_is_not_sent_when_state_commit_fails(self):
        camp = campaign()
        state = self.base_state()
        state["pending_approval"] = self.pending_state(camp)["pending_approval"]
        state["pending_approval"]["card_sent"] = False
        self.write_state(state)
        with (
            patch.object(posting_schedule, "_queue", return_value=[camp]),
            patch.object(posting_schedule, "instant_commit", new=AsyncMock(return_value=False)),
            patch.object(posting_schedule, "_send_approval_card", new=AsyncMock()) as send,
        ):
            result = await posting_schedule.tick()
        self.assertEqual(result["action"], "approval_pending")
        self.assertIn("card nahi bheja", result["reason"])
        send.assert_not_awaited()

    async def test_yes_callback_does_not_publish_when_approval_commit_fails(self):
        camp = campaign()
        self.write_state(self.pending_state(camp))
        with (
            patch.object(posting_schedule, "instant_commit", new=AsyncMock(return_value=False)),
            patch.object(posting_schedule, "_post_campaign_clip", new=AsyncMock()) as publish,
            patch.object(posting_schedule, "_send_text", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule.handle_callback(
                "clipapprove", "clip-test", owner_verified=True
            )
        self.assertFalse(result["handled"])
        self.assertEqual(result["reason"], "state commit failed")
        publish.assert_not_awaited()

    async def test_no_callback_deletes_clip_and_queues_improved_remake(self):
        camp = campaign()
        self.write_state(self.pending_state(camp))
        with (
            patch.object(clip_pipeline, "reject_clip", return_value=True) as reject,
            patch.object(posting_schedule, "_send_text", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule.handle_callback(
                "clipreject", "clip-test", owner_verified=True
            )
        self.assertTrue(result["rejected"])
        reject.assert_called_once()
        state = self.read_state()
        self.assertIsNone(state["pending_approval"])
        self.assertTrue(state["remake_queue"][0]["improved"])
        self.assertIn("Reason", result["message"])
        self.assertIn("Options", result["message"])

    async def test_gap_prevents_new_approval(self):
        camp = campaign()
        state = self.base_state()
        state["last_post_at"] = (NOW - timedelta(minutes=30)).isoformat()
        self.write_state(state)
        with (
            patch.object(posting_schedule, "_queue", return_value=[camp]),
            patch.object(posting_schedule, "_send_approval_card", new=AsyncMock()) as send,
        ):
            result = await posting_schedule.tick()
        self.assertEqual(result["action"], "wait")
        send.assert_not_awaited()
        self.assertIsNone(self.read_state()["pending_approval"])

    async def test_daily_rule_allows_other_campaign_but_not_same_campaign(self):
        first = campaign("camp-1", "Reach")
        second = campaign("camp-2", "Clip Farm")
        state = self.base_state()
        state["posted_today"] = {first["id"]: {"platforms": "instagram"}}
        self.assertEqual(posting_schedule._next_campaign(state, [first, second])["id"], second["id"])
        state["posted_today"][second["id"]] = {"platforms": "youtube"}
        self.assertIsNone(posting_schedule._next_campaign(state, [first, second]))

    async def test_direct_post_without_approval_is_blocked(self):
        with patch.object(posting_schedule, "_publish_clip", new=AsyncMock()) as publish:
            result = await posting_schedule._post_campaign_clip("Reach", {}, clip=clip())
        self.assertFalse(result["posted"])
        self.assertIn("approval", result["reason"])
        publish.assert_not_awaited()

    async def test_unverified_callback_cannot_publish(self):
        camp = campaign()
        self.write_state(self.pending_state(camp))
        with patch.object(posting_schedule, "_post_campaign_clip", new=AsyncMock()) as publish:
            result = await posting_schedule.handle_callback(
                "clipapprove", "clip-test", owner_verified=False
            )
        self.assertFalse(result["handled"])
        publish.assert_not_awaited()
        self.assertIsNotNone(self.read_state()["pending_approval"])

    async def test_staggered_youtube_respects_gap_and_keeps_platform_list_clean(self):
        camp = campaign()
        video = clip(camp)
        video["last_link"] = "https://youtube.com/shorts/video-1"
        state = self.base_state()
        state["posted_today"] = {
            camp["id"]: {"brand": camp["brand"], "platforms": "instagram", "links": {}}
        }
        state["last_post_at"] = (NOW - timedelta(minutes=30)).isoformat()
        state["pending_yt"] = {
            "approved": True,
            "at": NOW.isoformat(),
            "brand": camp["brand"],
            "campaign_key": camp["id"],
            "clip": video,
        }
        errorbox = Mock()
        with patch("yt_poster.post_video", new=AsyncMock(return_value=True)) as post:
            changed = await posting_schedule._flush_pending_yt(state, errorbox)
            self.assertFalse(changed)
            post.assert_not_awaited()
            state["last_post_at"] = (NOW - timedelta(minutes=90)).isoformat()
            changed = await posting_schedule._flush_pending_yt(state, errorbox)
        self.assertTrue(changed)
        post.assert_awaited_once()
        self.assertEqual(state["posted_today"][camp["id"]]["platforms"], "instagram+youtube")
        self.assertIsNone(state["pending_yt"])

    async def test_youtube_fallback_keeps_instagram_retry(self):
        camp = campaign()
        video = clip(camp)
        video["last_link"] = "https://youtube.com/shorts/video-1"
        state = self.base_state()
        with (
            patch("ig_poster.post_reel", new=AsyncMock(return_value=False)),
            patch("yt_poster.post_video", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule._publish_clip(video, state, camp)
        self.assertTrue(result["posted"])
        self.assertEqual(result["platforms"], "youtube")
        pending = state["pending_ig"]
        self.assertTrue(pending["approved"])
        self.assertEqual(pending["campaign_key"], camp["id"])
        self.assertEqual(pending["at"], (NOW + timedelta(minutes=90)).isoformat())

    async def test_youtube_only_fallback_does_not_queue_instagram(self):
        camp = campaign()
        video = clip(camp)
        video["platforms"] = ["youtube"]
        video["last_link"] = "https://youtube.com/shorts/video-1"
        state = self.base_state()
        with (
            patch("ig_poster.post_reel", new=AsyncMock(return_value=False)),
            patch("yt_poster.post_video", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule._publish_clip(video, state, camp)
        self.assertTrue(result["posted"])
        self.assertIsNone(state.get("pending_ig"))

    async def test_pending_instagram_retry_marks_both_platforms(self):
        camp = campaign()
        video = clip(camp)
        video["last_link"] = "https://instagram.com/p/video-1"
        state = self.base_state()
        state["posted_today"] = {
            camp["id"]: {
                "brand": camp["brand"],
                "platforms": "youtube",
                "links": {"youtube": "https://youtube.com/shorts/video-1"},
                "posted": True,
            }
        }
        state["last_post_at"] = (NOW - timedelta(minutes=90)).isoformat()
        state["pending_ig"] = {
            "approved": True,
            "at": NOW.isoformat(),
            "brand": camp["brand"],
            "campaign_key": camp["id"],
            "campaign_data": camp,
            "clip": video,
            "retries": 0,
        }
        with patch("ig_poster.post_reel", new=AsyncMock(return_value=True)):
            changed = await posting_schedule._flush_pending_ig(state, Mock())
        self.assertTrue(changed)
        self.assertIsNone(state["pending_ig"])
        record = state["posted_today"][camp["id"]]
        self.assertEqual(record["platforms"], "instagram+youtube")
        self.assertEqual(record["links"]["instagram"], "https://instagram.com/p/video-1")

    async def test_failed_instagram_retry_stays_pending_for_retry(self):
        camp = campaign()
        state = self.base_state()
        state["last_post_at"] = (NOW - timedelta(minutes=90)).isoformat()
        state["pending_ig"] = {
            "approved": True,
            "at": NOW.isoformat(),
            "brand": camp["brand"],
            "campaign_key": camp["id"],
            "campaign_data": camp,
            "clip": clip(camp),
            "retries": 0,
        }
        with patch("ig_poster.post_reel", new=AsyncMock(return_value=False)):
            changed = await posting_schedule._flush_pending_ig(state, Mock())
        self.assertTrue(changed)
        self.assertIsNotNone(state["pending_ig"])
        self.assertEqual(state["pending_ig"]["retries"], 1)
        self.assertEqual(state["pending_ig"]["at"], (NOW + timedelta(minutes=10)).isoformat())

    def test_new_day_drops_pending_post_but_preserves_gap(self):
        state = self.base_state()
        state["day"] = "2026-12-23"
        state["last_post_at"] = (NOW - timedelta(minutes=10)).isoformat()
        state["pending_approval"] = {"id": "old"}
        state["pending_yt"] = {"approved": True}
        state["pending_ig"] = {"approved": True}
        posting_schedule._new_day(state, [campaign()])
        self.assertIsNone(state["pending_approval"])
        self.assertIsNone(state["pending_yt"])
        self.assertIsNone(state["pending_ig"])
        self.assertEqual(state["last_post_at"], (NOW - timedelta(minutes=10)).isoformat())

    async def test_half_ready_round_continues_with_failed_campaign_isolated(self):
        first = campaign("camp-1", "Reach")
        second = campaign("camp-2", "Clip Farm")
        state = self.base_state()
        state["failed_campaigns"] = {
            first["id"]: {"brand": first["brand"], "reason": "download fail"}
        }
        self.write_state(state)

        def ready(camp):
            return clip(camp) if camp["id"] == second["id"] else None

        with (
            patch.object(posting_schedule, "_queue", return_value=[first, second]),
            patch.object(posting_schedule, "_ready_clip_for_campaign", side_effect=ready),
            patch.object(posting_schedule, "_send_approval_card", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule.tick()
        self.assertEqual(result["action"], "approval_requested")
        self.assertEqual(result["campaign"], second["brand"])
        self.assertEqual(result["ready_ratio"], 0.5)
        self.assertIn(first["id"], self.read_state()["failed_campaigns"])

    async def test_clip_exception_skips_campaign_and_requests_next_ready_approval(self):
        first = campaign("camp-1", "Reach")
        second = campaign("camp-2", "Clip Farm")
        self.write_state(self.base_state())

        def ready(camp):
            return clip(camp) if camp["id"] == second["id"] else None

        with (
            patch.object(posting_schedule, "_queue", return_value=[first, second]),
            patch.object(posting_schedule, "_ready_clip_for_campaign", side_effect=ready),
            patch.object(clip_pipeline, "run_once", side_effect=RuntimeError("boom")) as run,
            patch.object(posting_schedule, "_send_approval_card", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule.tick()
        self.assertEqual(result["action"], "approval_requested")
        self.assertEqual(result["campaign"], second["brand"])
        run.assert_called_once_with(max_clips=1, preferred_brand=first["brand"])
        state = self.read_state()
        self.assertIn(first["id"], state["failed_campaigns"])
        self.assertNotIn(second["id"], state["failed_campaigns"])
        self.assertEqual(state["pending_approval"]["campaign_key"], second["id"])

    async def test_not_ready_campaign_does_not_block_next_ready_campaign(self):
        first = campaign("camp-1", "Reach")
        second = campaign("camp-2", "Clip Farm")
        self.write_state(self.base_state())

        def ready(camp):
            return clip(camp) if camp["id"] == second["id"] else None

        with (
            patch.object(posting_schedule, "_queue", return_value=[first, second]),
            patch.object(posting_schedule, "_ready_clip_for_campaign", side_effect=ready),
            patch.object(clip_pipeline, "run_once", return_value={"made": 0}) as run,
            patch.object(posting_schedule, "_send_approval_card", new=AsyncMock(return_value=True)),
        ):
            result = await posting_schedule.tick()
        self.assertEqual(result["action"], "approval_requested")
        self.assertEqual(result["campaign"], second["brand"])
        run.assert_called_once_with(max_clips=1, preferred_brand=first["brand"])
        state = self.read_state()
        self.assertEqual(state["failed_campaigns"][first["id"]]["reason"], "clip ready nahi tha")
        self.assertEqual(state["pending_approval"]["campaign_key"], second["id"])

    async def test_clip_generation_is_capped_once_per_tick(self):
        first = campaign("camp-1", "Reach")
        second = campaign("camp-2", "Clip Farm")
        self.write_state(self.base_state())
        with (
            patch.object(posting_schedule, "_queue", return_value=[first, second]),
            patch.object(posting_schedule, "_ready_clip_for_campaign", return_value=None),
            patch.object(clip_pipeline, "run_once", return_value={"made": 0}) as run,
        ):
            result = await posting_schedule.tick()
        self.assertEqual(result["action"], "wait")
        run.assert_called_once()
        state = self.read_state()
        self.assertIn(first["id"], state["failed_campaigns"])
        self.assertNotIn(second["id"], state["failed_campaigns"])

    def test_ready_clips_can_return_every_campaign(self):
        entries = [
            {"campaign": f"Brand {index}", "video_id": str(index), "status": "ready_to_post"}
            for index in range(3)
        ]
        with (
            patch.object(clip_pipeline, "_load_manifest", return_value=entries),
            patch.object(clip_pipeline, "_clip_entry_errors", return_value=[]),
        ):
            self.assertEqual(len(clip_pipeline.ready_clips(limit=None)), 3)
            self.assertEqual(len(clip_pipeline.ready_clips(limit=2)), 2)

    def test_campaign_alarm_records_quality_link_and_availability(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = os.path.join(tmp, "campaign_updates.jsonl")
            with (
                patch.object(campaign_alarm, "LEDGER_PATH", ledger),
                patch.object(campaign_alarm.config, "STATE_DIR", tmp),
            ):
                entry = campaign_alarm.record_update(
                    "Reach",
                    "instagram",
                    "https://post.example/1",
                    join_url="https://campaign.example/camp-1",
                )
                self.assertEqual(entry["quality_check_url"], "https://campaign.example/camp-1")
                self.assertEqual(entry["availability"], "pending_quality_check")
                self.assertTrue(campaign_alarm.mark_submitted("Reach", "https://post.example/1"))
                with open(ledger, encoding="utf-8") as handle:
                    saved = json.loads(handle.readline())
                self.assertEqual(saved["availability"], "submitted")

    def test_reject_clip_deletes_only_clip_files_and_manifest_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            clips_dir = os.path.join(tmp, "drafts", "clips", "reach")
            os.makedirs(clips_dir)
            out = os.path.join(clips_dir, "video-1.mp4")
            caption = os.path.join(clips_dir, "video-1.txt")
            for path in (out, caption):
                with open(path, "w", encoding="utf-8") as handle:
                    handle.write("data")
            manifest = os.path.join(tmp, "manifest.jsonl")
            entry = {
                "campaign": "Reach",
                "video_id": "video-1",
                "status": "ready_to_post",
                "out": out,
                "caption": caption,
            }
            with open(manifest, "w", encoding="utf-8") as handle:
                handle.write(json.dumps(entry) + "\n")
            with (
                patch.object(clip_pipeline, "STATE_DIR", tmp),
                patch.object(clip_pipeline, "MANIFEST_PATH", manifest),
                patch.object(clip_pipeline, "CLIPS_DIR", os.path.join(tmp, "drafts", "clips")),
            ):
                self.assertTrue(clip_pipeline.reject_clip("Reach", "video-1", "owner denied"))
            self.assertFalse(os.path.exists(out))
            self.assertFalse(os.path.exists(caption))
            with open(manifest, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), "")


if __name__ == "__main__":
    unittest.main()

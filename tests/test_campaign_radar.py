import json
import os
import sys
import tempfile
import types
import unittest
from unittest.mock import AsyncMock, patch

import campaign_radar
import executors


class FakeInlineKeyboardButton:
    def __init__(self, text, callback_data=None):
        self.text = text
        self.callback_data = callback_data


class FakeInlineKeyboardMarkup:
    def __init__(self, inline_keyboard):
        self.inline_keyboard = inline_keyboard


fake_telegram = types.ModuleType("telegram")
fake_telegram.InlineKeyboardButton = FakeInlineKeyboardButton
fake_telegram.InlineKeyboardMarkup = FakeInlineKeyboardMarkup


def campaign(cid, brand):
    return {
        "id": cid,
        "brand": brand,
        "title": f"{brand} campaign",
        "rate": "1",
        "score": 4.0,
        "join_url": f"https://campaign.example/{cid}",
        "rules": "",
        "sources": [],
        "platforms": ["youtube"],
    }


class CampaignRadarJoinTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state_dir = os.path.join(self.tmp.name, "state")
        self.radar_dir = os.path.join(self.state_dir, "campaign_radar")
        os.makedirs(self.radar_dir)
        self.joined_path = os.path.join(self.radar_dir, "joined.jsonl")
        self.state_path = os.path.join(self.radar_dir, "state.json")
        self.patchers = [
            patch.object(campaign_radar, "STATE_DIR", self.radar_dir),
            patch.object(campaign_radar, "JOINED_PATH", self.joined_path),
            patch.object(campaign_radar, "STATE_PATH", self.state_path),
            patch.object(campaign_radar, "RULES_DIR", os.path.join(self.radar_dir, "rules")),
            patch.object(campaign_radar, "CLIP_CHAT_PATH", os.path.join(self.state_dir, "clip_chat.json")),
            patch.object(campaign_radar.config, "STATE_DIR", self.state_dir),
            patch.object(campaign_radar, "_record"),
            patch.object(campaign_radar.campaign_compliance, "assessment", return_value={"conflicts": []}),
            patch.dict(sys.modules, {"telegram": fake_telegram}),
        ]
        for patcher in self.patchers:
            patcher.start()

    def tearDown(self):
        for patcher in reversed(self.patchers):
            patcher.stop()
        self.tmp.cleanup()

    def write_state(self, camps):
        with open(self.state_path, "w", encoding="utf-8") as handle:
            json.dump({"recent": {camp["id"]: camp for camp in camps}}, handle)

    def write_joined(self, *camps):
        with open(self.joined_path, "w", encoding="utf-8") as handle:
            for camp in camps:
                handle.write(json.dumps({"id": camp["id"], "status": "joined"}) + "\n")

    def joined_entries(self):
        with open(self.joined_path, encoding="utf-8") as handle:
            return [json.loads(line) for line in handle if line.strip()]

    def normal_markup(self, camps):
        return FakeInlineKeyboardMarkup([
            [
                FakeInlineKeyboardButton(f"✅ 4/10 · {camp['brand']}", callback_data=f"crjoin:{camp['id']}"),
                FakeInlineKeyboardButton("➖", callback_data=f"crskip:{camp['id']}"),
            ]
            for camp in camps
        ])

    def test_multiple_joins_are_appended_once(self):
        camps = [campaign("camp-1", "One"), campaign("camp-2", "Two")]
        self.write_state(camps)
        self.assertTrue(campaign_radar.handle_button("camp-1", True).startswith("✅ JOINED:"))
        self.assertTrue(campaign_radar.handle_button("camp-2", True).startswith("✅ JOINED:"))
        self.assertTrue(campaign_radar.handle_button("camp-1", True).startswith("✅ JOINED:"))
        self.assertEqual([entry["id"] for entry in self.joined_entries()], ["camp-1", "camp-2"])

    async def test_join_commit_is_forced_and_contains_all_joins(self):
        camps = [campaign("camp-1", "One"), campaign("camp-2", "Two")]
        self.write_state(camps)
        campaign_radar.handle_button("camp-1", True)
        campaign_radar.handle_button("camp-2", True)
        with patch.object(executors, "commit_site_file", new=AsyncMock(return_value=True)) as commit:
            self.assertTrue(await campaign_radar.commit_joined())
        commit.assert_awaited_once()
        args, kwargs = commit.await_args
        self.assertEqual(args[0], "state/campaign_radar/joined.jsonl")
        self.assertTrue(kwargs["force"])
        self.assertIn("camp-1", args[1])
        self.assertIn("camp-2", args[1])

    async def test_instant_commit_also_forces_joined_file(self):
        camp = campaign("camp-1", "One")
        self.write_state([camp])
        campaign_radar.handle_button("camp-1", True)
        with patch.object(executors, "commit_site_file", new=AsyncMock(return_value=True)) as commit:
            await campaign_radar.instant_commit()
        joined_call = next(
            call for call in commit.await_args_list
            if call.args[0] == "state/campaign_radar/joined.jsonl"
        )
        self.assertTrue(joined_call.kwargs["force"])

    def test_local_join_failure_is_not_reported_as_success(self):
        camp = campaign("camp-1", "One")
        self.write_state([camp])
        with patch.object(campaign_radar, "_append_joined", return_value=False):
            reply = campaign_radar.handle_button("camp-1", True)
        self.assertTrue(reply.startswith("❌ JOINED save fail"))
        self.assertFalse(reply.startswith("✅"))

    async def test_remote_join_failure_is_not_reported_as_success(self):
        camp = campaign("camp-1", "One")
        self.write_state([camp])
        with patch.object(campaign_radar, "commit_joined", new=AsyncMock(return_value=False)):
            reply, committed = await campaign_radar.handle_button_with_commit("camp-1", True)
        self.assertFalse(committed)
        self.assertTrue(reply.startswith("❌ JOINED save fail"))
        self.assertFalse(reply.startswith("✅"))

    async def test_remote_join_success_returns_committed(self):
        camp = campaign("camp-1", "One")
        self.write_state([camp])
        with patch.object(campaign_radar, "commit_joined", new=AsyncMock(return_value=True)) as commit:
            reply, committed = await campaign_radar.handle_button_with_commit("camp-1", True)
        self.assertTrue(committed)
        self.assertTrue(reply.startswith("✅ JOINED:"))
        commit.assert_awaited_once()

    def test_keyboard_marks_all_joined_campaigns(self):
        camps = [campaign("camp-1", "One"), campaign("camp-2", "Two"), campaign("camp-3", "Three")]
        self.write_joined(camps[0], camps[1])
        markup = campaign_radar.refresh_keyboard(self.normal_markup(camps))
        first_buttons = [row[0] for row in markup.inline_keyboard]
        self.assertIn("JOINED", first_buttons[0].text)
        self.assertIn("JOINED", first_buttons[1].text)
        self.assertIsNone(first_buttons[0].callback_data)
        self.assertIsNone(first_buttons[1].callback_data)
        self.assertEqual(first_buttons[2].callback_data, "crjoin:camp-3")
        self.assertEqual(markup.inline_keyboard[0][1].callback_data, "crskip:camp-1")

    def test_new_keyboard_does_not_offer_join_for_joined_campaign(self):
        camps = [campaign("camp-1", "One"), campaign("camp-2", "Two")]
        for camp in camps:
            camp["_score"] = {"score": 4.0}
        self.write_joined(camps[0])
        markup = campaign_radar._keyboard(camps)
        self.assertIsNone(markup.inline_keyboard[0][0].callback_data)
        self.assertIn("JOINED", markup.inline_keyboard[0][0].text)
        self.assertEqual(markup.inline_keyboard[1][0].callback_data, "crjoin:camp-2")

    def test_failed_commit_keeps_retry_button(self):
        camps = [campaign("camp-1", "One"), campaign("camp-2", "Two")]
        self.write_joined(*camps)
        markup = campaign_radar.refresh_keyboard(self.normal_markup(camps), retry_ids={"camp-1"})
        retry = markup.inline_keyboard[0][0]
        self.assertEqual(retry.callback_data, "crjoin:camp-1")
        self.assertIn("retry", retry.text)
        self.assertIsNone(markup.inline_keyboard[1][0].callback_data)
        recovered = campaign_radar.refresh_keyboard(markup)
        self.assertEqual(recovered.inline_keyboard[0][0].text, "✅ JOINED · 4/10 · One")
        self.assertIsNone(recovered.inline_keyboard[0][0].callback_data)


if __name__ == "__main__":
    unittest.main()

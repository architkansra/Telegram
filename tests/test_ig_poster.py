import os
import tempfile
import unittest
from unittest.mock import AsyncMock, patch

import ig_poster


class FakeResponse:
    def __init__(self, payload, status_code=200):
        self.payload = payload
        self.status_code = status_code
        self.headers = {}
        self.text = ""

    def json(self):
        return self.payload


class FakeGraphClient:
    def __init__(self):
        self.posts = []

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return None

    async def post(self, url, data=None, **kwargs):
        self.posts.append((url, data or {}))
        if url.endswith("/media"):
            return FakeResponse({"id": "creation-1"})
        if url.endswith("/media_publish"):
            return FakeResponse({"id": "post-1"})
        raise AssertionError(url)

    async def get(self, url, **params):
        if url.endswith("/creation-1"):
            return FakeResponse({"status_code": "FINISHED"})
        if url.endswith("/post-1"):
            return FakeResponse({"permalink": "https://instagram.com/p/post-1"})
        raise AssertionError(url)


class InstagramPosterTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.patchers = [
            patch.object(ig_poster.config, "GITHUB_REPO", "owner/repo"),
            patch.object(ig_poster.config, "STATE_DIR", self.tmp.name),
            patch.object(ig_poster, "ENC_PATH", os.path.join(self.tmp.name, "ig_token.enc")),
            patch.object(ig_poster, "dry_run", return_value=False),
            patch.object(ig_poster.campaign_compliance, "validate_caption", return_value=[]),
            patch("clip_pipeline.mark_posted"),
            patch("campaign_alarm.posted_alarm"),
            patch("errorbox.record_event"),
            patch("errorbox.record_error"),
        ]
        for patcher in self.patchers:
            patcher.start()

    def tearDown(self):
        for patcher in reversed(self.patchers):
            patcher.stop()
        self.tmp.cleanup()

    def test_public_video_url_uses_existing_pages_clip(self):
        clip = {
            "out": "drafts/clips/reach/video.mp4",
            "url": "https://source.example/video",
        }
        with patch.object(ig_poster.os.path, "exists", return_value=True):
            url = ig_poster._public_video_url(clip)
        self.assertEqual(url, "https://owner.github.io/repo/drafts/clips/reach/video.mp4")

    async def test_verify_caches_instagram_account(self):
        responses = {
            "me": {"id": "fb-1", "name": "Page"},
            "me/accounts": {
                "data": [{"name": "Page", "instagram_business_account": {"id": "ig-123"}}]
            },
            "ig-123": {"username": "iguser", "media_count": 4},
            "me/permissions": {
                "data": [
                    {"permission": "instagram_content_publish", "status": "granted"},
                    {"permission": "instagram_basic", "status": "granted"},
                    {"permission": "pages_show_list", "status": "granted"},
                ]
            },
        }

        async def fake_g(client, path, **params):
            return responses[path]

        with (
            patch.object(ig_poster, "_g", new=fake_g),
            patch.object(ig_poster, "exchange_long_lived", new=AsyncMock(return_value="")),
            patch.object(ig_poster, "_save_cached", return_value=True) as save,
            patch.object(ig_poster, "_report"),
            patch.object(ig_poster.httpx, "AsyncClient", return_value=FakeGraphClient()),
        ):
            result = await ig_poster.verify()
        self.assertTrue(result["ok"])
        self.assertEqual(save.call_args.args[0]["ig_user_id"], "ig-123")
        self.assertEqual(save.call_args.args[0]["ig_username"], "iguser")

    async def test_post_reel_resolves_missing_id_and_uses_pages_video(self):
        clip = {
            "campaign": "Reach",
            "video_id": "video-1",
            "title": "Test clip",
            "out": "drafts/clips/reach/video-1.mp4",
            "url": "https://source.example/video-1",
            "platforms": ["instagram"],
            "join_url": "https://campaign.example/1",
        }
        client = FakeGraphClient()
        with (
            patch.object(ig_poster, "_load_cached", return_value={}),
            patch.object(ig_poster, "verify", new=AsyncMock(return_value={"ok": True, "ig_user_id": "ig-123"})) as verify,
            patch.object(ig_poster, "_working_token", return_value="test-token"),
            patch.object(ig_poster.httpx, "AsyncClient", return_value=client),
            patch.object(ig_poster.os.path, "exists", return_value=True),
        ):
            result = await ig_poster.post_reel(clip)
        self.assertTrue(result)
        verify.assert_awaited_once()
        create = next(data for url, data in client.posts if url.endswith("/ig-123/media"))
        self.assertEqual(
            create["video_url"],
            "https://owner.github.io/repo/drafts/clips/reach/video-1.mp4",
        )
        self.assertEqual(clip["last_link"], "https://instagram.com/p/post-1")


if __name__ == "__main__":
    unittest.main()

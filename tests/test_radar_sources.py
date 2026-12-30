import unittest
from unittest.mock import patch

import radar


class FakeResponse:
    def __init__(self, payload=None, status_code=200, text=""):
        self.payload = payload
        self.status_code = status_code
        self.text = text

    def json(self):
        return self.payload


class FakeClient:
    def __init__(self, response):
        self.response = response
        self.url = ""
        self.kwargs = {}

    async def get(self, url, **kwargs):
        self.url = url
        self.kwargs = kwargs
        return self.response


class RadarSourceTest(unittest.IsolatedAsyncioTestCase):
    async def test_github_open_source_filters_repositories_and_uses_no_auth(self):
        client = FakeClient(FakeResponse({
            "items": [
                {
                    "full_name": "owner/repo",
                    "description": "Dummy tool",
                    "license": {"spdx_id": "MIT"},
                    "archived": False,
                    "fork": False,
                },
                {"full_name": "owner/no-license", "license": None},
                {"full_name": "owner/archived", "license": {"spdx_id": "MIT"}, "archived": True},
                {"full_name": "owner/fork", "license": {"spdx_id": "MIT"}, "fork": True},
            ]
        }))
        lines = await radar._github_open_source(client)
        self.assertEqual(lines, ["open-source candidate: owner/repo — Dummy tool"])
        self.assertIn("license:mit", client.url)
        self.assertNotIn("Authorization", client.kwargs["headers"])

    async def test_arxiv_reads_public_titles(self):
        client = FakeClient(FakeResponse(
            text=(
                "<feed><title>Feed</title>"
                "<entry><title> First &amp; AI tools </title></entry>"
                "<entry><title><b>Second</b> paper</title></entry></feed>"
            )
        ))
        lines = await radar._arxiv(client)
        self.assertEqual(lines, ["arxiv: First & AI tools", "arxiv: Second paper"])
        self.assertIn("export.arxiv.org", client.url)

    async def test_new_sources_are_registered_and_fail_closed(self):
        names = {name for name, _ in radar.SOURCES}
        self.assertIn("github_open_source", names)
        self.assertIn("arxiv", names)
        client = FakeClient(FakeResponse(status_code=503))
        with patch("errorbox.record_event") as record:
            self.assertEqual(await radar._arxiv(client), [])
            record.assert_called_once()


if __name__ == "__main__":
    unittest.main()

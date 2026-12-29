import unittest
from unittest.mock import AsyncMock, patch

import anything_api
import prospector


class AnythingRadarRobustnessTest(unittest.IsolatedAsyncioTestCase):
    async def test_radar_lines_skips_raised_call(self):
        async def fake_call(site, op, args, fields):
            if site == "arxiv":
                raise RuntimeError("boom")
            return {"ok": True, "data": [{"title": f"{site} {op}"}]}

        with patch.object(anything_api, "call", new=fake_call):
            lines = await anything_api.radar_lines()

        self.assertEqual(len(lines), 2)
        self.assertTrue(all(line.startswith("anything hacker-news:") for line in lines))


class ProspectorRobustnessTest(unittest.IsolatedAsyncioTestCase):
    async def test_score_prospect_brain_exception_returns_retry(self):
        with patch.object(prospector.llm, "brain", new=AsyncMock(side_effect=RuntimeError("boom"))):
            score, angle = await prospector._score_prospect(
                [1],
                "icp",
                {"url": "https://example.com", "title": "title", "snippet": "snippet", "email": ""},
            )

        self.assertEqual(score, -1)
        self.assertEqual(angle, "")


if __name__ == "__main__":
    unittest.main()

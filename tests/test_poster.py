import unittest
from types import SimpleNamespace

import poster


class PosterTest(unittest.TestCase):
    def test_posting_agents_exclude_commander_proposals(self):
        commander = SimpleNamespace(work=SimpleNamespace(kind="commander"))
        article = SimpleNamespace(work=SimpleNamespace(kind="article"))
        self.assertEqual(poster._posting_agents([commander, article]), [article])

    def test_posting_agents_keep_regular_work(self):
        article = SimpleNamespace(work=SimpleNamespace(kind="article"))
        post = SimpleNamespace(work=SimpleNamespace(kind="post"))
        self.assertEqual(poster._posting_agents([article, post]), [article, post])


if __name__ == "__main__":
    unittest.main()

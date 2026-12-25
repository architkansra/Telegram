import unittest

import agent_scheduler


class AgentSchedulerTest(unittest.TestCase):
    def test_timeout_backoff_defers_agent_until_retry_time(self):
        last_run = {"social": 0}
        retry_after = {}
        self.assertTrue(agent_scheduler.is_due("social", 3600, last_run, retry_after, 10000))
        retry_at = agent_scheduler.defer_timeout(retry_after, "social", 3600, 10000)
        self.assertEqual(retry_at, 10300)
        self.assertFalse(agent_scheduler.is_due("social", 3600, last_run, retry_after, 10200))
        self.assertTrue(agent_scheduler.is_due("social", 3600, last_run, retry_after, 10300))
        agent_scheduler.clear_timeout(retry_after, "social")
        self.assertEqual(retry_after, {})

    def test_short_agent_gets_bounded_backoff(self):
        retry_after = {}
        retry_at = agent_scheduler.defer_timeout(retry_after, "article", 60, 500)
        self.assertEqual(retry_at, 560)

    def test_overdue_order_uses_last_successful_run(self):
        last_run = {"social": 100, "article": 500}
        now = 1000
        self.assertGreater(
            agent_scheduler.overdue_seconds("social", 300, last_run, now),
            agent_scheduler.overdue_seconds("article", 300, last_run, now),
        )


if __name__ == "__main__":
    unittest.main()

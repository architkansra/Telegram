import unittest
from unittest.mock import patch

import warmup


class WarmupTimeoutTest(unittest.TestCase):
    def test_remaining_timeout_caps_call_at_deadline(self):
        with patch("warmup.time.time", return_value=100.0):
            self.assertEqual(warmup._remaining_timeout(110.0), 10.0)

    def test_remaining_timeout_uses_configured_cap(self):
        with patch("warmup.time.time", return_value=100.0):
            self.assertEqual(warmup._remaining_timeout(1000.0), warmup.CALL_TIMEOUT_S)

    def test_remaining_timeout_returns_zero_after_deadline(self):
        with patch("warmup.time.time", return_value=111.0):
            self.assertEqual(warmup._remaining_timeout(110.0), 0.0)


if __name__ == "__main__":
    unittest.main()

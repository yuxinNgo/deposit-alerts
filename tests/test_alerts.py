import unittest
from alerts.rules import DepositEvent, dedup_key, should_notify


class TestAlerts(unittest.TestCase):
    def test_dedup_key(self):
        ev = DepositEvent("ESC-01", "FUNDED", 120.0)
        self.assertEqual(dedup_key(ev), "esc-01:funded")

    def test_dispute_always_notifies(self):
        ev = DepositEvent("ESC-02", "DISPUTE_OPENED", 1.0)
        self.assertTrue(should_notify(ev, min_amount=100.0))

    def test_small_non_critical_filtered(self):
        ev = DepositEvent("ESC-03", "FUNDED", 5.0)
        self.assertFalse(should_notify(ev, min_amount=10.0))


if __name__ == "__main__":
    unittest.main()

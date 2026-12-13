import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from reservations import Ledger  # noqa: E402


class Baseline(unittest.TestCase):
    def test_reserve_within_stock(self):
        led = Ledger({"widget": 5})
        self.assertTrue(led.reserve("o1", "widget", 3))
        self.assertEqual(led.available("widget"), 2)

    def test_cannot_oversell(self):
        led = Ledger({"widget": 5})
        led.reserve("o1", "widget", 3)
        self.assertFalse(led.reserve("o2", "widget", 3))
        self.assertEqual(led.available("widget"), 2)

    def test_release_returns_units(self):
        led = Ledger({"widget": 5})
        led.reserve("o1", "widget", 5)
        led.release("o1")
        self.assertEqual(led.available("widget"), 5)

    def test_zero_qty_rejected(self):
        with self.assertRaises(ValueError):
            Ledger({"w": 1}).reserve("o", "w", 0)


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_retry_is_idempotent(self):
        led = Ledger({"widget": 5})
        self.assertTrue(led.reserve("o1", "widget", 3))
        self.assertTrue(led.reserve("o1", "widget", 3))
        self.assertEqual(led.available("widget"), 2)

    def test_same_order_different_qty_is_rejected(self):
        led = Ledger({"widget": 5})
        led.reserve("o1", "widget", 3)
        with self.assertRaises(ValueError):
            led.reserve("o1", "widget", 4)
        self.assertEqual(led.available("widget"), 2)

    def test_expiry(self):
        led = Ledger({"widget": 5})
        led.reserve("o1", "widget", 5, now=0, ttl=60)
        self.assertEqual(led.available("widget", now=59), 0)
        self.assertEqual(led.available("widget", now=61), 5)


if __name__ == "__main__":
    unittest.main()

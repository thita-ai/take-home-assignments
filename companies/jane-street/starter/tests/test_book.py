import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from book import Book  # noqa: E402

STRETCH = os.environ.get("STRETCH")


class Stage1(unittest.TestCase):
    def test_best_prices(self):
        b = Book()
        b.add("1", "B", 99, 10)
        b.add("2", "B", 98, 5)
        b.add("3", "S", 101, 7)
        self.assertEqual(b.best_bid(), 99)
        self.assertEqual(b.best_ask(), 101)

    def test_empty_book(self):
        b = Book()
        self.assertIsNone(b.best_bid())
        self.assertIsNone(b.best_ask())

    def test_cancel(self):
        b = Book()
        b.add("1", "B", 99, 10)
        self.assertTrue(b.cancel("1"))
        self.assertFalse(b.cancel("1"))
        self.assertIsNone(b.best_bid())

    def test_duplicate_id(self):
        b = Book()
        b.add("1", "B", 99, 10)
        with self.assertRaises(ValueError):
            b.add("1", "S", 105, 1)


class Stage2And3(unittest.TestCase):
    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_crossing_order_trades_at_resting_price(self):
        b = Book()
        b.add("s", "S", 100, 5)
        trades = b.add("b", "B", 102, 5)
        self.assertEqual(trades, [("b", "s", 100, 5)])
        self.assertIsNone(b.best_ask())

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_price_time_priority(self):
        b = Book()
        b.add("s1", "S", 100, 3)
        b.add("s2", "S", 100, 3)
        b.add("s3", "S", 99, 1)
        trades = b.add("b", "B", 100, 5)
        self.assertEqual(trades, [("b", "s3", 99, 1), ("b", "s1", 100, 3), ("b", "s2", 100, 1)])

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_partial_fill_leaves_remainder_resting(self):
        b = Book()
        b.add("s", "S", 100, 2)
        trades = b.add("b", "B", 100, 5)
        self.assertEqual(trades, [("b", "s", 100, 2)])
        self.assertEqual(b.best_bid(), 100)


if __name__ == "__main__":
    unittest.main()

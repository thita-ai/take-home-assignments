import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from book import Book  # noqa: E402


class Baseline(unittest.TestCase):
    def test_rests_when_not_crossing(self):
        b = Book()
        self.assertEqual(b.submit("a", "buy", 99, 10), [])
        self.assertEqual(b.submit("b", "sell", 101, 10), [])
        self.assertEqual((b.best_bid(), b.best_ask()), (99, 101))

    def test_trade_at_resting_price(self):
        b = Book()
        b.submit("a", "sell", 100, 5)
        self.assertEqual(b.submit("b", "buy", 102, 5), [("a", "b", 100, 5)])

    def test_time_priority_within_a_price(self):
        b = Book()
        b.submit("a", "sell", 100, 5)
        b.submit("b", "sell", 100, 5)
        self.assertEqual(b.submit("c", "buy", 100, 5), [("a", "c", 100, 5)])

    def test_partial_fill_leaves_remainder(self):
        b = Book()
        b.submit("a", "sell", 100, 3)
        self.assertEqual(b.submit("b", "buy", 100, 5), [("a", "b", 100, 3)])
        self.assertEqual(b.best_bid(), 100)


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_cancel(self):
        b = Book()
        b.submit("a", "sell", 100, 5)
        self.assertTrue(b.cancel("a"))
        self.assertFalse(b.cancel("a"))
        self.assertIsNone(b.best_ask())

    def test_immediate_or_cancel_does_not_rest(self):
        b = Book()
        b.submit("a", "sell", 100, 2)
        fills = b.submit("b", "buy", 100, 5, ioc=True)
        self.assertEqual(fills, [("a", "b", 100, 2)])
        self.assertIsNone(b.best_bid())

    def test_cancels_do_not_make_matching_slow(self):
        """Work is counted as executed lines of book.py, not seconds, so it is the same on every machine."""
        here = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        n, limit = [0], 3000000

        class Over(Exception):
            pass

        def tracer(frame, event, arg):
            if not os.path.abspath(frame.f_code.co_filename).startswith(here):
                return None

            def local(frame, event, arg):
                if event == "line":
                    n[0] += 1
                    if n[0] > limit:
                        raise Over()
                return local
            return local

        b = Book()
        sys.settrace(tracer)
        try:
            for i in range(5000):
                b.submit(f"s{i}", "sell", 100 + i % 50, 1)
            for i in range(0, 5000, 2):
                self.assertTrue(b.cancel(f"s{i}"))  # cancel every other resting order
            fills = []
            for i in range(2500):
                fills += b.submit(f"b{i}", "buy", 150, 1)
        except Over:
            self.fail("more than 3,000,000 lines executed for 5,000 orders and 2,500 cancels: cancel or matching is not sub-linear")
        finally:
            sys.settrace(None)
        self.assertEqual(len(fills), 2500)
        self.assertTrue(all(int(f[0][1:]) % 2 == 1 for f in fills))  # only the orders that were not cancelled trade


if __name__ == "__main__":
    unittest.main()

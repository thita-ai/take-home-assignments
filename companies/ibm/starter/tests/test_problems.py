import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from problems import first_unique_char, pair_count, top_customers  # noqa: E402

STRETCH = os.environ.get("STRETCH")


class _Over(Exception):
    pass


def count_lines(fn, *args, limit):
    """Run fn and count Python lines executed in the starter code (not the clock), aborting past `limit`."""
    here = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    n = [0]

    def tracer(frame, event, arg):
        if not os.path.abspath(frame.f_code.co_filename).startswith(here):
            return None

        def local(frame, event, arg):
            if event == "line":
                n[0] += 1
                if n[0] > limit:
                    raise _Over()
            return local
        return local

    sys.settrace(tracer)
    try:
        return fn(*args)
    finally:
        sys.settrace(None)


class CountedStr(str):
    """A str that counts how many times .count is called, so we measure work and not time."""
    calls = 0

    def count(self, *a):
        CountedStr.calls += 1
        return str.count(self, *a)


class Correct(unittest.TestCase):
    def test_first_unique(self):
        self.assertEqual(first_unique_char("leetcode"), 0)
        self.assertEqual(first_unique_char("aabb"), -1)
        self.assertEqual(first_unique_char("aabbc"), 4)
        self.assertEqual(first_unique_char(""), -1)

    def test_pair_count(self):
        self.assertEqual(pair_count([1, 2, 3, 4], 5), 2)
        self.assertEqual(pair_count([2, 2, 2], 4), 3)
        self.assertEqual(pair_count([], 1), 0)

    def test_top_customers(self):
        orders = [("b", 5), ("a", 5), ("c", 1), ("b", 1)]
        self.assertEqual(top_customers(orders, 2), ["b", "a"])
        self.assertEqual(top_customers(orders, 10), ["b", "a", "c"])


class Fast(unittest.TestCase):
    """Work is measured by lines executed and calls made, never by the clock, so results are the same on any machine."""

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_pair_count_does_linear_work(self):
        nums = [i % 100 for i in range(3000)]
        try:
            got = count_lines(pair_count, nums, 100, limit=200000)
        except _Over:
            self.fail("pair_count executed more than 200,000 lines for 3,000 numbers: it is still quadratic")
        self.assertGreater(got, 0)

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_first_unique_does_not_rescan_per_character(self):
        s = CountedStr("ab" * 5000 + "z")
        CountedStr.calls = 0
        self.assertEqual(first_unique_char(s), 10000)
        self.assertLessEqual(CountedStr.calls, 60, "one s.count per character rescans the string each time")


if __name__ == "__main__":
    unittest.main()

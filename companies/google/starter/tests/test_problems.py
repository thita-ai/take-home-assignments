import os, random, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from problems import longest_unique_window, merge_intervals


class Correctness(unittest.TestCase):
    def test_merge_basic(self):
        self.assertEqual(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]])

    def test_merge_touching_and_empty(self):
        self.assertEqual(merge_intervals([[1, 4], [4, 5]]), [[1, 5]])
        self.assertEqual(merge_intervals([]), [])

    def test_merge_unsorted_nested(self):
        self.assertEqual(merge_intervals([[5, 6], [1, 10], [2, 3]]), [[1, 10]])

    def test_window(self):
        self.assertEqual(longest_unique_window("abcabcbb"), 3)
        self.assertEqual(longest_unique_window("bbbb"), 1)
        self.assertEqual(longest_unique_window(""), 0)
        self.assertEqual(longest_unique_window("pwwkew"), 3)


class Over(Exception):
    pass


def lines_used(fn, *args, limit):
    """Run fn(*args) and count the Python lines executed in the starter code. Returns the count, or None if it went past
    `limit` (the run is stopped at that point, so a slow baseline fails fast). Counting lines instead of reading a clock
    means the result is the same on every machine."""
    here = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    n = [0]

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

    sys.settrace(tracer)
    try:
        fn(*args)
    except Over:
        return None
    finally:
        sys.settrace(None)
    return n[0]


@unittest.skipUnless(os.environ.get("STRETCH"), "performance goals: STRETCH=1 make test")
class Speed(unittest.TestCase):
    def test_merge_does_near_linear_work(self):
        rng = random.Random(1)
        data = [[a, a + rng.randint(0, 5)] for a in (rng.randint(0, 10**6) for _ in range(2000))]
        used = lines_used(merge_intervals, data, limit=200000)
        self.assertIsNotNone(used, "merge_intervals ran more than 200,000 lines for 2,000 intervals: still quadratic or worse")

    def test_window_does_near_linear_work(self):
        s = "".join(random.Random(2).choice("abcdefghijklmnopqrstuvwxyz") for _ in range(2000))
        used = lines_used(longest_unique_window, s, limit=100000)
        self.assertIsNotNone(used, "longest_unique_window ran more than 100,000 lines for 2,000 characters: still checks every substring")


if __name__ == "__main__":
    unittest.main()

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from playback import watch_seconds  # noqa: E402


def ev(user, title, kind, t):
    return {"user": user, "title": title, "type": kind, "t": t}


class Baseline(unittest.TestCase):
    def test_single_session(self):
        events = [ev("u", "x", "start", 0), ev("u", "x", "stop", 90)]
        self.assertEqual(watch_seconds(events), {"x": 90})

    def test_two_users_add_up(self):
        events = [ev("u", "x", "start", 0), ev("v", "x", "start", 5), ev("u", "x", "stop", 10), ev("v", "x", "stop", 25)]
        self.assertEqual(watch_seconds(events), {"x": 30})

    def test_unsorted_input(self):
        events = [ev("u", "x", "stop", 40), ev("u", "x", "start", 10)]
        self.assertEqual(watch_seconds(events), {"x": 30})

    def test_stop_without_start_is_ignored(self):
        self.assertEqual(watch_seconds([ev("u", "x", "stop", 5)]), {})


class Stretch(unittest.TestCase):
    """The kind of change request that arrives mid-task."""

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_second_start_closes_nothing_and_counts_once(self):
        events = [ev("u", "x", "start", 0), ev("u", "x", "start", 10), ev("u", "x", "stop", 30)]
        self.assertEqual(watch_seconds(events), {"x": 20})

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_sessions_over_a_cap_are_clipped(self):
        events = [ev("u", "x", "start", 0), ev("u", "x", "stop", 100000)]
        self.assertEqual(watch_seconds(events, max_session=3600), {"x": 3600})


if __name__ == "__main__":
    unittest.main()

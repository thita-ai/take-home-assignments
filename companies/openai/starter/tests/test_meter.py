import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from meter import Meter, DAY

STRETCH = os.environ.get("STRETCH")
CHECK = os.environ.get("CHECK") or STRETCH


def ev(i, customer, units, ts=0):
    return {"id": i, "customer": customer, "units": units, "ts": ts}


class Baseline(unittest.TestCase):
    def test_sums_units_per_customer_and_day(self):
        m = Meter({})
        m.record(ev("1", "a", 5))
        m.record(ev("2", "a", 7, ts=10))
        m.record(ev("3", "b", 1))
        self.assertEqual((m.used("a", 0), m.used("b", 0)), (12, 1))

    def test_days_are_separate(self):
        m = Meter({})
        m.record(ev("1", "a", 5, ts=DAY - 1))
        m.record(ev("2", "a", 6, ts=DAY))
        self.assertEqual((m.used("a", 0), m.used("a", 1)), (5, 6))

    def test_unknown_customer_or_day_is_zero(self):
        self.assertEqual(Meter({}).used("nobody", 3), 0)

    def test_bad_units_rejected(self):
        for bad in (0, -4, 2.5, "7"):
            with self.assertRaises(ValueError):
                Meter({}).record(ev("1", "a", bad))


@unittest.skipUnless(CHECK, "needs your work: make check")
class Requirements(unittest.TestCase):
    def test_duplicate_id_counts_once(self):
        m = Meter({})
        m.record(ev("1", "a", 5))
        m.record(ev("1", "a", 5))
        self.assertEqual(m.used("a", 0), 5)

    def test_same_id_with_different_content_is_an_error(self):
        m = Meter({})
        m.record(ev("1", "a", 5))
        with self.assertRaises(ValueError):
            m.record(ev("1", "a", 6))
        self.assertEqual(m.used("a", 0), 5)

    def test_eighty_percent_alert(self):
        m = Meter({"a": 100})
        self.assertEqual(m.record(ev("1", "a", 79)), [])
        self.assertEqual(m.record(ev("2", "a", 1)), [{"customer": "a", "day": 0, "threshold": 80}])
        self.assertEqual(m.record(ev("3", "a", 5)), [])

    def test_one_event_can_cross_both_thresholds_lowest_first(self):
        m = Meter({"a": 100})
        got = m.record(ev("1", "a", 150))
        self.assertEqual([x["threshold"] for x in got], [80, 100])

    def test_each_alert_fires_once_per_customer_per_day(self):
        m = Meter({"a": 10})
        self.assertEqual(len(m.record(ev("1", "a", 10))), 2)
        self.assertEqual(m.record(ev("2", "a", 10)), [])
        self.assertEqual(len(m.record(ev("3", "a", 10, ts=DAY))), 2)

    def test_duplicate_event_does_not_alert_twice(self):
        m = Meter({"a": 10})
        self.assertEqual(len(m.record(ev("1", "a", 10))), 2)
        self.assertEqual(m.record(ev("1", "a", 10)), [])

    def test_customer_without_limit_never_alerts(self):
        self.assertEqual(Meter({"a": 10}).record(ev("1", "b", 10**6)), [])

    def test_late_event_counts_for_its_own_day(self):
        m = Meter({"a": 100})
        m.record(ev("1", "a", 10, ts=DAY * 2))
        got = m.record(ev("2", "a", 100, ts=5))  # arrives after a later day's event
        self.assertEqual([(x["day"], x["threshold"]) for x in got], [(0, 80), (0, 100)])
        self.assertEqual((m.used("a", 0), m.used("a", 2)), (100, 10))

    def test_report_rows(self):
        m = Meter({"b": 200, "a": 100, "idle": 50})
        m.record(ev("1", "a", 85))
        m.record(ev("2", "b", 1))
        m.record(ev("3", "free", 7))
        self.assertEqual(m.report(0), [
            {"customer": "a", "used": 85, "limit": 100, "percent": 85},
            {"customer": "b", "used": 1, "limit": 200, "percent": 0},
            {"customer": "free", "used": 7, "limit": None, "percent": None},
            {"customer": "idle", "used": 0, "limit": 50, "percent": 0},
        ])


@unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_used_window_is_the_trailing_24_hours(self):
        m = Meter({})
        m.record(ev("1", "a", 4, ts=1000))
        m.record(ev("2", "a", 6, ts=1000 + DAY - 1))
        self.assertEqual(m.used_window("a", now=1000 + DAY - 1), 10)
        self.assertEqual(m.used_window("a", now=1000 + DAY), 6)  # the first event is exactly 24h old: out

    def test_per_customer_day_boundary(self):
        m = Meter({}, tz_offsets={"a": 19800})  # UTC+05:30
        m.record(ev("1", "a", 3, ts=DAY - 19800))  # local midnight: day 1 for "a"
        self.assertEqual((m.used("a", 0), m.used("a", 1)), (0, 3))


if __name__ == "__main__":
    unittest.main()

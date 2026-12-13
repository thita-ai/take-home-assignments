import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from ledger import Ledger, fare_cents  # noqa: E402

STRETCH = os.environ.get("STRETCH")


def trip(tid, rider, km, minutes, surge=1.0, t0=1000):
    return [
        {"id": tid + "-1", "trip": tid, "type": "requested", "ts": t0, "rider": rider, "surge": surge},
        {"id": tid + "-2", "trip": tid, "type": "started", "ts": t0 + 60},
        {"id": tid + "-3", "trip": tid, "type": "completed", "ts": t0 + 60 + minutes * 60, "km": km},
    ]


class Fares(unittest.TestCase):
    def test_fare_without_surge(self):
        self.assertEqual(fare_cents(10, 20), 250 + 1200 + 600)

    def test_fare_rounds_half_up(self):
        self.assertEqual(fare_cents(1, 1, 1.5), int((250 + 120 + 30) * 1.5 + 0.5))

    def test_totals_per_rider(self):
        led = Ledger()
        for e in trip("a", "r1", 5, 10) + trip("b", "r1", 2, 5) + trip("c", "r2", 1, 1):
            led.apply(e)
        self.assertEqual(led.totals()["r1"], fare_cents(5, 10) + fare_cents(2, 5))
        self.assertEqual(led.totals()["r2"], fare_cents(1, 1))

    def test_cancelled_trip_is_free(self):
        led = Ledger()
        led.apply({"id": "x1", "trip": "x", "type": "requested", "ts": 1, "rider": "r9"})
        led.apply({"id": "x2", "trip": "x", "type": "cancelled", "ts": 2})
        self.assertEqual(led.totals(), {})


class Hard(unittest.TestCase):
    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_duplicate_events_are_ignored(self):
        led = Ledger()
        for e in trip("a", "r1", 5, 10):
            led.apply(e)
            led.apply(e)
        self.assertEqual(led.totals(), {"r1": fare_cents(5, 10)})

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_out_of_order_events(self):
        led = Ledger()
        evs = trip("a", "r1", 5, 10)
        for e in reversed(evs):
            led.apply(e)
        self.assertEqual(led.totals(), {"r1": fare_cents(5, 10)})

    @unittest.skipUnless(STRETCH, "stretch: STRETCH=1 make test")
    def test_completed_after_cancel_is_rejected(self):
        led = Ledger()
        evs = trip("a", "r1", 5, 10)
        led.apply(evs[0])
        led.apply({"id": "c", "trip": "a", "type": "cancelled", "ts": 1100})
        led.apply(evs[1])
        led.apply(evs[2])
        self.assertEqual(led.totals(), {})


if __name__ == "__main__":
    unittest.main()

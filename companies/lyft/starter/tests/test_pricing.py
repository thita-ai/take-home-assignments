import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pricing import fare, surge_multiplier


class Baseline(unittest.TestCase):
    def test_simple_fare(self):
        self.assertEqual(fare(10, 20), 19.0)

    def test_minimum_fare(self):
        self.assertEqual(fare(0.5, 2), 5.0)

    def test_multiplier_applies(self):
        self.assertEqual(fare(10, 20, 2.0), 38.0)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            fare(-1, 5)


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_balanced_market_has_no_surge(self):
        self.assertEqual(surge_multiplier(10, 10), 1.0)

    def test_undersupply_raises_price_but_is_capped(self):
        self.assertGreater(surge_multiplier(30, 10), 1.0)
        self.assertEqual(surge_multiplier(1000, 1), 3.0)

    def test_zero_drivers_does_not_crash(self):
        self.assertEqual(surge_multiplier(5, 0), 3.0)

    def test_monotonic_in_requests(self):
        vals = [surge_multiplier(r, 10) for r in range(0, 60, 5)]
        self.assertEqual(vals, sorted(vals))


if __name__ == "__main__":
    unittest.main()

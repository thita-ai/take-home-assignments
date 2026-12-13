import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from books import monthly_report  # noqa: E402

TX = [
    {"date": "2026-03-02", "memo": "ADOBE CREATIVE", "cents": -5499},
    {"date": "2026-03-09", "memo": "Client payment", "cents": 120000},
    {"date": "2026-03-20", "memo": "Uber trip", "cents": -2250},
    {"date": "2026-04-01", "memo": "Mystery vendor", "cents": -1000},
]


class Baseline(unittest.TestCase):
    def test_month_totals(self):
        r = monthly_report(TX)
        self.assertEqual(r["2026-03"]["in"], 120000)
        self.assertEqual(r["2026-03"]["out"], 7749)

    def test_categories(self):
        r = monthly_report(TX)
        self.assertEqual(r["2026-03"]["by_category"], {"software": 5499, "travel": 2250})
        self.assertEqual(r["2026-04"]["by_category"], {"uncategorized": 1000})


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_exact_duplicates_are_counted_once(self):
        dup = TX + [dict(TX[0])]
        self.assertEqual(monthly_report(dup)["2026-03"]["out"], 7749)

    def test_user_rules_override_builtin(self):
        r = monthly_report([{"date": "2026-05-01", "memo": "Uber Eats lunch", "cents": -1500}],
                           user_rules=[("uber eats", "meals")])
        self.assertEqual(r["2026-05"]["by_category"], {"meals": 1500})

    def test_refunds_reduce_a_category(self):
        tx = [{"date": "2026-05-01", "memo": "Staples", "cents": -4000},
              {"date": "2026-05-03", "memo": "Staples refund", "cents": 1000}]
        self.assertEqual(monthly_report(tx)["2026-05"]["by_category"], {"office": 3000})


if __name__ == "__main__":
    unittest.main()

import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from report import build_report  # noqa: E402
from store import Store  # noqa: E402

N = 200
PLANS = {
    "free": {"label": "Free", "price_cents": 0},
    "pro": {"label": "Pro", "price_cents": 1900},
    "team": {"label": "Team", "price_cents": 4900},
    "biz": {"label": "Business", "price_cents": 9900},
    "ent": {"label": "Enterprise", "price_cents": 29900},
}
BASELINE_CALLS = 2 * N  # 400


def make_store(seed):
    rng = random.Random(seed)
    plan_ids = list(PLANS) + ["retired"]  # "retired" is not in the store
    customers = {
        f"c{i}": {"name": f"Customer {i}", "plan_id": rng.choice(plan_ids)} for i in range(N)
    }
    return Store(customers, PLANS), list(customers)


def expected(store, ids):
    rows = []
    for cid in ids:
        c = store._customers.get(cid)
        if c is None:
            continue
        p = store._plans.get(c["plan_id"])
        rows.append((c["name"], p["label"] if p else "none", p["price_cents"] if p else 0))
    return rows


class Correctness(unittest.TestCase):
    def test_matches_reference(self):
        for seed in range(5):
            store, ids = make_store(seed)
            self.assertEqual(build_report(store, ids), expected(store, ids))

    def test_unknown_ids_skipped_and_duplicates_kept_in_order(self):
        store, ids = make_store(7)
        mixed = [ids[3], "nope", ids[3], ids[10], "also-nope", ids[0]]
        self.assertEqual(build_report(store, mixed), expected(store, mixed))

    def test_missing_plan_reported_as_none(self):
        store = Store({"a": {"name": "A", "plan_id": "gone"}}, PLANS)
        self.assertEqual(build_report(store, ["a"]), [("A", "none", 0)])

    def test_empty_input(self):
        store, _ = make_store(1)
        self.assertEqual(build_report(store, []), [])


class Cost(unittest.TestCase):
    def test_not_worse_than_baseline(self):
        store, ids = make_store(1)
        build_report(store, ids)
        self.assertLessEqual(store.calls, BASELINE_CALLS)

    @unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
    def test_stretch_cache_plans(self):
        store, ids = make_store(1)
        build_report(store, ids)
        self.assertLessEqual(store.calls, N + len(PLANS) + 1)

    @unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
    def test_stretch_batch_everything(self):
        store, ids = make_store(1)
        build_report(store, ids)
        self.assertLessEqual(store.calls, 6)


if __name__ == "__main__":
    unittest.main()

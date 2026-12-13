import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from consensus import aggregate, worker_accuracy

DATA = [("t1", "a", "cat"), ("t1", "b", "cat"), ("t1", "c", "dog"),
        ("t2", "a", "dog"), ("t2", "b", "cat"), ("t2", "c", "dog")]


class Baseline(unittest.TestCase):
    def test_majority(self):
        self.assertEqual(aggregate(DATA), {"t1": "cat", "t2": "dog"})

    def test_tie_breaks_alphabetically(self):
        self.assertEqual(aggregate([("t", "a", "z"), ("t", "b", "m")]), {"t": "m"})

    def test_repeat_vote_keeps_last(self):
        self.assertEqual(aggregate([("t", "a", "x"), ("t", "a", "y"), ("t", "b", "y")]), {"t": "y"})

    def test_worker_accuracy(self):
        acc = worker_accuracy(DATA, aggregate(DATA))
        self.assertEqual(acc["a"], 1.0)
        self.assertAlmostEqual(acc["b"], 0.5)

    def test_empty(self):
        self.assertEqual(aggregate([]), {})


@unittest.skipUnless(os.environ.get("STRETCH"), "needs your weighting work: STRETCH=1 make test")
class Weighted(unittest.TestCase):
    def test_reliable_workers_outvote_unreliable_ones(self):
        from consensus import aggregate_weighted
        data = []
        for i in range(10):   # a, b, e agree on every ordinary task; c and d are wrong on every one
            data += [(f"g{i}", w, "x") for w in "abe"] + [(f"g{i}", w, "y") for w in "cd"]
        data += [("hard", "a", "x"), ("hard", "c", "y"), ("hard", "d", "y")]
        self.assertEqual(aggregate(data)["hard"], "y")            # plain majority picks y
        self.assertEqual(aggregate_weighted(data)["hard"], "x")   # accuracy weights flip it

    def test_single_vote_tasks_keep_their_vote(self):
        from consensus import aggregate_weighted
        self.assertEqual(aggregate_weighted([("t", "a", "q")]), {"t": "q"})

    def test_empty_input(self):
        from consensus import aggregate_weighted
        self.assertEqual(aggregate_weighted([]), {})

    def test_matches_majority_when_everyone_is_equally_good(self):
        from consensus import aggregate_weighted
        self.assertEqual(aggregate_weighted(DATA)["t1"], "cat")


if __name__ == "__main__":
    unittest.main()

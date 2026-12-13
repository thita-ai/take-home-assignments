import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from compact import merge_runs, compact, merge_iter, RunError


class Baseline(unittest.TestCase):
    def test_merges_in_key_order(self):
        self.assertEqual(merge_runs([[(1, "a"), (4, "d")], [(2, "b"), (3, "c")]]),
                         [(1, "a"), (2, "b"), (3, "c"), (4, "d")])

    def test_empty_inputs(self):
        self.assertEqual(merge_runs([]), [])
        self.assertEqual(merge_runs([[], []]), [])

    def test_keeps_older_first_on_equal_keys(self):
        self.assertEqual(merge_runs([[(1, "old")], [(1, "new")]]), [(1, "old"), (1, "new")])

    def test_rejects_unsorted_run(self):
        with self.assertRaises(RunError):
            merge_runs([[(2, "b"), (1, "a")]])

    def test_does_not_mutate_inputs(self):
        runs = [[(1, "a")], [(0, "z")]]
        merge_runs(runs)
        self.assertEqual(runs, [[(1, "a")], [(0, "z")]])


@unittest.skipUnless(os.environ.get("STRETCH"), "stretch goal: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_newest_wins(self):
        self.assertEqual(compact([[(1, "old"), (2, "x")], [(1, "new")]]), [(1, "new"), (2, "x")])

    def test_tombstone_hides_older_value_and_is_dropped(self):
        self.assertEqual(compact([[(1, "a"), (2, "b")], [(1, None)]]), [(2, "b")])

    def test_tombstone_can_be_kept(self):
        self.assertEqual(compact([[(1, "a")], [(1, None)]], drop_tombstones=False), [(1, None)])

    def test_merge_iter_is_lazy(self):
        def endless():
            i = 0
            while True:
                yield (i, "v"); i += 2
        it = merge_iter([endless(), iter([(1, "w"), (3, "w")])])
        self.assertEqual([next(it) for _ in range(4)], [(0, "v"), (1, "w"), (2, "v"), (3, "w")])


if __name__ == "__main__":
    unittest.main()

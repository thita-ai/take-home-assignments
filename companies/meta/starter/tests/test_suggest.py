import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from suggest import suggest  # noqa: E402

G = {
    "ana": {"bo", "cy"},
    "bo": {"ana", "dee", "eli"},
    "cy": {"ana", "dee"},
    "dee": {"bo", "cy"},
    "eli": {"bo"},
    "fay": set(),
}


class Baseline(unittest.TestCase):
    def test_most_mutual_first(self):
        self.assertEqual(suggest(G, "ana"), ["dee", "eli"])

    def test_excludes_self_and_friends(self):
        out = suggest(G, "ana")
        self.assertNotIn("ana", out)
        self.assertNotIn("bo", out)

    def test_unknown_or_isolated_user(self):
        self.assertEqual(suggest(G, "fay"), [])
        self.assertEqual(suggest(G, "nobody"), [])

    def test_k_limits_results(self):
        self.assertEqual(suggest(G, "ana", k=1), ["dee"])


class Stretch(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_blocked_users_never_suggested(self):
        self.assertEqual(suggest(G, "ana", blocked={"dee"}), ["eli"])

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_one_sided_edges_are_symmetrised(self):
        g = {"a": {"b"}, "b": set(), "c": {"b"}}
        self.assertEqual(suggest(g, "a"), ["c"])


if __name__ == "__main__":
    unittest.main()

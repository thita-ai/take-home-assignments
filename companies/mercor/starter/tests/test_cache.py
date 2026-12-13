import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from cache import ReadThroughCache

STRETCH = os.environ.get("STRETCH")


class Clock:
    def __init__(self): self.t = 0.0
    def now(self): return self.t


def make(**kw):
    calls = []
    def loader(key):
        calls.append(key)
        if key == "boom":
            raise RuntimeError("backend down")
        return key.upper()
    clock = Clock()
    return ReadThroughCache(loader, clock, **kw), calls, clock


class Baseline(unittest.TestCase):
    def test_returns_the_loaders_value(self):
        c, _, _ = make()
        self.assertEqual(c.get("a"), "A")

    def test_loader_error_propagates(self):
        c, _, _ = make()
        with self.assertRaises(RuntimeError):
            c.get("boom")

    def test_stats_start_at_zero(self):
        c, _, _ = make()
        self.assertEqual(c.stats(), {"hits": 0, "misses": 0, "hit_rate": 0.0})


@unittest.skipUnless(STRETCH, "needs your caching work: STRETCH=1 make test")
class Requirements(unittest.TestCase):
    def test_repeated_key_is_loaded_once(self):
        c, calls, _ = make()
        c.get("a"); c.get("a"); c.get("a")
        self.assertEqual(calls, ["a"])
        self.assertEqual(c.stats(), {"hits": 2, "misses": 1, "hit_rate": 2 / 3})

    def test_least_recently_used_key_is_evicted(self):
        c, calls, _ = make(capacity=2)
        c.get("a"); c.get("b"); c.get("a")      # "b" is now the least recently used
        c.get("c")                               # evicts "b"
        c.get("a")                               # still cached
        c.get("b")                               # must be reloaded
        self.assertEqual(calls, ["a", "b", "c", "b"])

    def test_entry_expires_after_ttl(self):
        c, calls, clock = make(ttl=10.0)
        c.get("a"); clock.t = 9.9; c.get("a")
        self.assertEqual(calls, ["a"])
        clock.t = 10.0; c.get("a")               # exactly ttl old counts as expired
        self.assertEqual(calls, ["a", "a"])

    def test_loader_error_is_not_cached(self):
        c, calls, _ = make()
        for _ in range(2):
            with self.assertRaises(RuntimeError):
                c.get("boom")
        self.assertEqual(calls, ["boom", "boom"])


@unittest.skipUnless(STRETCH, "needs your caching work: STRETCH=1 make test")
class Stretch(unittest.TestCase):
    def test_expired_entries_do_not_count_against_capacity(self):
        c, calls, clock = make(capacity=2, ttl=5.0)
        c.get("a"); c.get("b"); clock.t = 6.0
        c.get("c"); c.get("d")                   # both stale entries are dropped first, nothing live is evicted
        c.get("d")
        self.assertEqual(calls, ["a", "b", "c", "d"])

    def test_invalidate_forces_a_reload(self):
        c, calls, _ = make()
        c.get("a"); c.invalidate("a"); c.get("a")
        self.assertEqual(calls, ["a", "a"])
        c.invalidate("never-seen")               # unknown keys are ignored


if __name__ == "__main__":
    unittest.main()

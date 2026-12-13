"""Read-through cache skeleton. Original practice code, not any company's assignment.

`loader(key)` is slow and expensive. `ReadThroughCache` sits in front of it. A fake clock keeps tests
deterministic: `clock.now()` returns seconds as a float. Nothing here sleeps.
"""


class ReadThroughCache:
    def __init__(self, loader, clock, capacity=128, ttl=60.0):
        self.loader, self.clock = loader, clock
        self.capacity, self.ttl = capacity, ttl
        self.hits = 0
        self.misses = 0

    def get(self, key):
        """Return the value for `key`.

        Baseline: calls the loader every time and remembers nothing, so every call is a miss.
        TODO (requirement 1): serve repeated keys from memory.
        TODO (requirement 2): never hold more than `capacity` keys; evict the least recently used.
        TODO (requirement 3): an entry older than `ttl` seconds is reloaded.
        TODO (requirement 4): a loader error propagates and is not cached.
        """
        self.misses += 1
        return self.loader(key)

    def stats(self):
        """Return {"hits", "misses", "hit_rate"}; hit_rate is 0.0 when nothing has been requested."""
        total = self.hits + self.misses
        return {"hits": self.hits, "misses": self.misses, "hit_rate": self.hits / total if total else 0.0}

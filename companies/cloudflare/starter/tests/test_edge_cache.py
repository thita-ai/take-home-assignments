import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from edge_cache import handle  # noqa: E402


class Origin:
    def __init__(self, responses=None):
        self.responses = responses or {}
        self.calls = []

    def __call__(self, url):
        self.calls.append(url)
        return self.responses.get(url, (200, "body:" + url))


def get(url):
    return {"method": "GET", "url": url}


class Baseline(unittest.TestCase):
    def test_returns_origin_status_and_body(self):
        origin = Origin({"/x": (200, "hello")})
        self.assertEqual(handle(get("/x"), origin, 0, {})[:2], (200, "hello"))

    def test_origin_errors_are_passed_through(self):
        origin = Origin({"/x": (503, "down")})
        self.assertEqual(handle(get("/x"), origin, 0, {})[:2], (503, "down"))

    def test_different_urls_get_different_bodies(self):
        origin = Origin()
        cache = {}
        a = handle(get("/a"), origin, 0, cache)[1]
        b = handle(get("/b"), origin, 1, cache)[1]
        self.assertNotEqual(a, b)

    def test_non_get_is_never_answered_from_memory(self):
        origin = Origin()
        cache = {}
        post = {"method": "POST", "url": "/x"}
        handle(post, origin, 0, cache)
        handle(post, origin, 1, cache)
        self.assertEqual(len(origin.calls), 2)


class Stretch(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_second_get_within_ttl_is_a_hit(self):
        origin = Origin()
        cache = {}
        handle(get("/x"), origin, 0, cache, ttl=60)
        status, body, state = handle(get("/x"), origin, 30, cache, ttl=60)
        self.assertEqual((status, state), (200, "HIT"))
        self.assertEqual(len(origin.calls), 1)

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_entry_expires_after_ttl(self):
        origin = Origin()
        cache = {}
        handle(get("/x"), origin, 0, cache, ttl=60)
        self.assertEqual(handle(get("/x"), origin, 59, cache, ttl=60)[2], "HIT")
        self.assertEqual(handle(get("/x"), origin, 61, cache, ttl=60)[2], "MISS")
        self.assertEqual(len(origin.calls), 2)

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_errors_are_not_cached_but_recovery_is(self):
        replies = [(503, "down"), (200, "ok")]

        def flaky(url):
            return replies.pop(0) if replies else (200, "ok")

        cache = {}
        self.assertEqual(handle(get("/x"), flaky, 0, cache)[0], 503)
        self.assertEqual(handle(get("/x"), flaky, 1, cache)[:2], (200, "ok"))
        self.assertEqual(handle(get("/x"), flaky, 2, cache)[2], "HIT")

    @unittest.skipUnless(os.environ.get("STRETCH"), "set STRETCH=1")
    def test_post_invalidates_the_cached_url(self):
        origin = Origin()
        cache = {}
        handle(get("/x"), origin, 0, cache)
        self.assertEqual(handle(get("/x"), origin, 1, cache)[2], "HIT")
        handle({"method": "POST", "url": "/x"}, origin, 2, cache)
        self.assertEqual(handle(get("/x"), origin, 3, cache)[2], "MISS")


if __name__ == "__main__":
    unittest.main()

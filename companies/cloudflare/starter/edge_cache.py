"""A tiny edge handler that sits in front of a slow origin server.

handle(request, origin, now, cache, ttl=60) -> (status, body, cache_state)
  request: {"method": "GET" or other, "url": str}
  origin(url) -> (status_code, body); each call is slow and costs money
  now: current time in seconds (a number you are given, never read the clock yourself)
  cache: a dict you may use to remember things between calls
  cache_state: "HIT" if served without calling the origin, otherwise "MISS" (or "BYPASS" for non-GET)
"""


def handle(request, origin, now, cache, ttl=60):
    """Baseline: pass every request straight to the origin. Nothing is remembered."""
    status, body = origin(request["url"])
    return status, body, "MISS"

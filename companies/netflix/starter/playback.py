"""Aggregate playback events into watch time per title.

An event is {"user": str, "title": str, "type": "start"|"stop", "t": int seconds}.
"""


def watch_seconds(events):
    """Baseline: for each user and title, a start followed by a stop adds (stop - start). Returns {title: seconds}."""
    open_at = {}
    totals = {}
    for e in sorted(events, key=lambda e: e["t"]):
        key = (e["user"], e["title"])
        if e["type"] == "start":
            open_at[key] = e["t"]
        elif e["type"] == "stop" and key in open_at:
            totals[e["title"]] = totals.get(e["title"], 0) + e["t"] - open_at.pop(key)
    return totals

"""Trip ledger: turns a stream of trip events into fares per rider.

Money is integer cents. Fare = BASE + PER_KM * km + PER_MIN * minutes, multiplied by the surge, rounded half up.
"""
BASE_CENTS = 250
PER_KM_CENTS = 120
PER_MIN_CENTS = 30


def fare_cents(distance_km, minutes, surge=1.0):
    raw = (BASE_CENTS + PER_KM_CENTS * distance_km + PER_MIN_CENTS * minutes) * surge
    return int(raw + 0.5)


class Ledger:
    """Events are dicts: {"id", "trip", "type", "ts", ...}. Types: requested, started, completed, cancelled."""

    def __init__(self):
        self.trips = {}

    def apply(self, event):
        trip = self.trips.setdefault(event["trip"], {"rider": None, "state": None})
        kind = event["type"]
        if kind == "requested":
            trip.update(rider=event["rider"], state="requested", surge=event.get("surge", 1.0))
        elif kind == "started":
            trip.update(state="started", started=event["ts"])
        elif kind == "completed":
            trip.update(state="completed", km=event["km"], minutes=(event["ts"] - trip["started"]) / 60)
        elif kind == "cancelled":
            trip["state"] = "cancelled"

    def totals(self):
        """Return {rider: cents} for completed trips."""
        out = {}
        for t in self.trips.values():
            if t["state"] == "completed":
                out[t["rider"]] = out.get(t["rider"], 0) + fare_cents(t["km"], t["minutes"], t["surge"])
        return out

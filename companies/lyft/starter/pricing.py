"""Fare and surge pricing for a ride marketplace. Standard library only.

Baseline: `fare()` from distance and duration. Stretch: `surge_multiplier()` from rolling demand vs supply.
"""
BASE = 2.00
PER_KM = 1.10
PER_MIN = 0.30
MIN_FARE = 5.00


def fare(km, minutes, multiplier=1.0):
    if km < 0 or minutes < 0:
        raise ValueError("negative trip")
    raw = (BASE + PER_KM * km + PER_MIN * minutes) * multiplier
    return round(max(raw, MIN_FARE), 2)


def surge_multiplier(requests, drivers, cap=3.0):
    """requests and drivers: counts in the last window for one zone. Return a multiplier in [1.0, cap]."""
    raise NotImplementedError("stretch goal")

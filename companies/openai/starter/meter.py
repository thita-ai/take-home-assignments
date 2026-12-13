"""Usage meter skeleton. Original practice code, not any company's assignment.

A platform bills customers by units consumed (think "tokens" or "API calls") and warns them as they approach a daily limit.
Events arrive from several services, so the same event can arrive twice and an event can arrive after later ones.
Time is always passed in as an integer number of seconds (`ts`), never read from the clock.
"""

DAY = 86400


class Meter:
    def __init__(self, limits):
        self.limits = dict(limits)  # customer -> daily limit in units; customers not listed have no limit
        self.totals = {}            # (customer, day) -> units

    def record(self, event):
        """Record one event {"id": str, "customer": str, "units": int, "ts": int}.

        Returns the list of alerts this event caused, each {"customer", "day", "threshold"}.

        Baseline: adds the units to the customer's total for the day containing ts, and never alerts.
        TODO (requirements 2 and 3): ignore duplicates, and emit the 80 and 100 percent alerts.
        """
        if not isinstance(event["units"], int) or event["units"] <= 0:
            raise ValueError("units must be a positive integer")
        day = event["ts"] // DAY
        key = (event["customer"], day)
        self.totals[key] = self.totals.get(key, 0) + event["units"]
        return []

    def used(self, customer, day):
        return self.totals.get((customer, day), 0)

    def report(self, day):
        """TODO (requirement 4): one row per customer for the given day, sorted by customer."""
        raise NotImplementedError

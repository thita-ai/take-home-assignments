"""Idempotent payments ledger (practice task, not Stripe's assignment)."""


class Payments:
    def __init__(self):
        self.charges = {}   # charge_id -> {"amount": int, "currency": str, "refunded": int}
        self._seen = {}     # idempotency_key -> charge_id
        self._n = 0

    def charge(self, idempotency_key, amount, currency="usd"):
        """Create a charge and return its id. amount is an integer number of minor units (cents).

        Baseline: validates amount, but a repeated idempotency_key creates a second charge.
        """
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("amount must be a positive integer")
        self._n += 1
        cid = f"ch_{self._n}"
        self.charges[cid] = {"amount": amount, "currency": currency, "refunded": 0}
        self._seen[idempotency_key] = cid
        return cid

    def refund(self, charge_id, amount):
        """Refund part or all of a charge. Total refunds may never exceed the charge."""
        c = self.charges[charge_id]
        if amount <= 0 or c["refunded"] + amount > c["amount"]:
            raise ValueError("invalid refund amount")
        c["refunded"] += amount
        return c["amount"] - c["refunded"]

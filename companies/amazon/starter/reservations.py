"""Inventory reservation ledger (practice task, not Amazon's assignment).

Orders reserve units of a SKU before they are picked. Reservations must never push reserved
units above on-hand stock, and a retried request must not reserve twice.
"""


class Ledger:
    def __init__(self, stock):
        self.stock = dict(stock)      # sku -> on-hand units
        self.reserved = {}            # order_id -> (sku, qty)

    def available(self, sku):
        used = sum(q for s, q in self.reserved.values() if s == sku)
        return self.stock.get(sku, 0) - used

    def reserve(self, order_id, sku, qty):
        """Return True if the reservation exists after the call, False if there is not enough stock.

        Baseline: no idempotency, no expiry. A second call with the same order_id overwrites the first.
        """
        if qty <= 0:
            raise ValueError("qty must be positive")
        if self.available(sku) < qty:
            return False
        self.reserved[order_id] = (sku, qty)
        return True

    def release(self, order_id):
        self.reserved.pop(order_id, None)

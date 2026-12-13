"""A small limit order book. Build it up in stages during the exercise.

Stage 1 (provided): add and cancel resting orders, read best bid and best ask.
Stage 2: match crossing orders with price-time priority.
Stage 3: partial fills, and reporting the trades that happened.
"""


class Book:
    def __init__(self):
        self.orders = {}
        self.seq = 0

    def add(self, oid, side, price, qty):
        """side is 'B' or 'S'. Returns a list of trades, each (buy_id, sell_id, price, qty)."""
        if oid in self.orders:
            raise ValueError("duplicate id")
        self.seq += 1
        self.orders[oid] = {"side": side, "price": price, "qty": qty, "seq": self.seq}
        return []

    def cancel(self, oid):
        return self.orders.pop(oid, None) is not None

    def best_bid(self):
        bids = [o["price"] for o in self.orders.values() if o["side"] == "B"]
        return max(bids) if bids else None

    def best_ask(self):
        asks = [o["price"] for o in self.orders.values() if o["side"] == "S"]
        return min(asks) if asks else None

"""Limit order book (practice task, not Optiver's assignment).

Prices and quantities are integers. Matching is price-time priority.
"""
import heapq
import itertools


class Book:
    def __init__(self):
        self._seq = itertools.count()
        self._bids = []   # heap of (-price, seq, order_id, qty)
        self._asks = []   # heap of (price, seq, order_id, qty)

    def submit(self, order_id, side, price, qty):
        """Submit a limit order. Return a list of fills (maker_id, taker_id, price, qty).

        Any unfilled remainder rests on the book. Baseline: limit orders only.
        """
        fills = []
        if side == "buy":
            while qty and self._asks and self._asks[0][0] <= price:
                p, seq, oid, q = heapq.heappop(self._asks)
                take = min(qty, q)
                fills.append((oid, order_id, p, take))
                qty -= take
                if q > take:
                    heapq.heappush(self._asks, (p, seq, oid, q - take))
            if qty:
                heapq.heappush(self._bids, (-price, next(self._seq), order_id, qty))
        else:
            while qty and self._bids and -self._bids[0][0] >= price:
                np_, seq, oid, q = heapq.heappop(self._bids)
                take = min(qty, q)
                fills.append((oid, order_id, -np_, take))
                qty -= take
                if q > take:
                    heapq.heappush(self._bids, (np_, seq, oid, q - take))
            if qty:
                heapq.heappush(self._asks, (price, next(self._seq), order_id, qty))
        return fills

    def best_bid(self):
        return -self._bids[0][0] if self._bids else None

    def best_ask(self):
        return self._asks[0][0] if self._asks else None

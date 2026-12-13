"""Order dispatch for a tiny delivery marketplace. Standard library only.

An order has a pickup point; a courier has a position and a capacity of one active order.
`assign(orders, couriers)` returns {order_id: courier_id}.

Baseline: first-come, first-served, each order takes the first free courier in list order.
It is valid but ignores distance. Your job is described in the README.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    id: str
    x: float
    y: float
    created_at: int = 0


@dataclass(frozen=True)
class Courier:
    id: str
    x: float
    y: float


def distance(ax, ay, bx, by):
    return abs(ax - bx) + abs(ay - by)


def assign(orders, couriers):
    result = {}
    free = list(couriers)
    for order in sorted(orders, key=lambda o: o.created_at):
        if not free:
            break
        result[order.id] = free.pop(0).id
    return result


def total_distance(orders, couriers, assignment):
    o = {x.id: x for x in orders}
    c = {x.id: x for x in couriers}
    return sum(distance(o[a].x, o[a].y, c[b].x, c[b].y) for a, b in assignment.items())

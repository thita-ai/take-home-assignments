"""Your task: make `build_report` cost fewer store calls without changing what it returns.

Input: a list of customer ids (may contain duplicates and ids the store does not know).
Output: one row per id that exists, in input order, as (name, plan_label, price_cents).
A customer whose plan is missing is reported with plan_label "none" and price 0.
"""


def build_report(store, customer_ids):
    """Baseline: two single-record calls per id."""
    rows = []
    for cid in customer_ids:
        customer = store.get_customer(cid)
        if customer is None:
            continue
        plan = store.get_plan(customer["plan_id"])
        if plan is None:
            rows.append((customer["name"], "none", 0))
        else:
            rows.append((customer["name"], plan["label"], plan["price_cents"]))
    return rows

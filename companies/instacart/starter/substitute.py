"""Pick a replacement for an out-of-stock grocery item.

An item is {"sku": str, "name": str, "category": str, "brand": str, "price": float, "in_stock": bool, "tags": set}.
"""


def pick_substitute(wanted, catalog):
    """Baseline: same category, in stock, closest price. Ties go to the lower sku. None when nothing fits."""
    pool = [i for i in catalog if i["in_stock"] and i["category"] == wanted["category"] and i["sku"] != wanted["sku"]]
    if not pool:
        return None
    return min(pool, key=lambda i: (abs(i["price"] - wanted["price"]), i["sku"]))

"""Inventory reconciliation job.

GET {base}/feed/a?page=N and GET {base}/feed/b?page=N each return {"items": [{"sku", "qty"}...], "next": <page number or null>}.
Start at page 1 and follow "next". Quantities for the same sku (case-insensitive) inside one feed are summed.
The report is {"only_a": [sku...], "only_b": [sku...], "mismatch": [{"sku", "a", "b"}...]}, every list sorted by sku.
"""
import json
import urllib.request


def fetch_page(base, feed, page):
    with urllib.request.urlopen("%s/feed/%s?page=%d" % (base, feed, page)) as r:
        return json.load(r)


def fetch_all(base, feed):
    items, page = [], 1
    while page:
        body = fetch_page(base, feed, page)
        items.extend(body["items"])
        page = body["next"]
    return items


def totals(items):
    out = {}
    for it in items:
        sku = it["sku"].strip().lower()
        out[sku] = out.get(sku, 0) + it["qty"]
    return out


def reconcile(a_items, b_items):
    a, b = totals(a_items), totals(b_items)
    return {
        "only_a": sorted(set(a) - set(b)),
        "only_b": sorted(set(b) - set(a)),
        "mismatch": [{"sku": s, "a": a[s], "b": b[s]} for s in sorted(set(a) & set(b)) if a[s] != b[s]],
    }


def run(base):
    return reconcile(fetch_all(base, "a"), fetch_all(base, "b"))

"""Small-business bookkeeping helper (practice task, not Intuit's assignment).

Transactions are dicts: {"date": "2026-03-14", "memo": "ADOBE CREATIVE", "cents": -5499}.
Negative cents are money out, positive are money in.
"""

RULES = [
    ("adobe", "software"),
    ("uber", "travel"),
    ("staples", "office"),
]


def categorize(memo):
    m = memo.lower()
    for needle, cat in RULES:
        if needle in m:
            return cat
    return "uncategorized"


def monthly_report(transactions):
    """Return {"2026-03": {"in": int, "out": int, "by_category": {cat: int}}} with all amounts in cents.

    "out" is reported as a positive number. Baseline: first matching rule wins, no duplicate detection.
    """
    report = {}
    for t in transactions:
        month = t["date"][:7]
        r = report.setdefault(month, {"in": 0, "out": 0, "by_category": {}})
        if t["cents"] >= 0:
            r["in"] += t["cents"]
        else:
            r["out"] += -t["cents"]
            cat = categorize(t["memo"])
            r["by_category"][cat] = r["by_category"].get(cat, 0) - t["cents"]
    return report

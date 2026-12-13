"""Three timed-assessment style problems. Correct but naive; make them fast without changing results."""


def first_unique_char(s):
    """Index of the first character that appears exactly once, or -1."""
    for i, ch in enumerate(s):
        if s.count(ch) == 1:
            return i
    return -1


def pair_count(nums, target):
    """Number of index pairs i < j with nums[i] + nums[j] == target."""
    n = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                n += 1
    return n


def top_customers(orders, k):
    """orders is a list of (customer, amount). Return the k customers with the largest total, ties by name."""
    totals = {}
    for c, a in orders:
        totals[c] = totals.get(c, 0) + a
    ranked = sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))
    return [c for c, _ in ranked[:k]]

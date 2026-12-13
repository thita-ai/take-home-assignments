"""Two short problems in the style candidates describe for online assessments. Original practice code,
not any company's questions. Each baseline is correct but slower than it should be."""


def merge_intervals(intervals):
    """Merge overlapping closed intervals. Baseline: repeated pairwise merging, O(n^2) worst case.
    Stretch: sort once and sweep, O(n log n)."""
    out = [list(i) for i in intervals]
    changed = True
    while changed:
        changed = False
        for i in range(len(out)):
            for j in range(i + 1, len(out)):
                a, b = out[i], out[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    out[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    del out[j]
                    changed = True
                    break
            if changed:
                break
    return sorted(out)


def longest_unique_window(s):
    """Length of the longest substring without repeating characters.
    Baseline: check every substring, O(n^3). Stretch: sliding window, O(n)."""
    best = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j + 1]
            if len(set(sub)) == len(sub):
                best = max(best, len(sub))
    return best

"""Merging sorted runs of key/value records, as a storage engine does when it compacts files. Standard library only.

A run is a list of (key, value) pairs sorted by key. Runs are given oldest first. A value of None is a tombstone
(the key was deleted).

Baseline: `merge_runs` returns every record from every run in key order, older runs first on equal keys.
Stretch: newest record wins per key, tombstones are dropped, and a lazy `merge_iter` that never builds the full list.
"""


class RunError(Exception):
    pass


def merge_runs(runs):
    for run in runs:
        keys = [k for k, _ in run]
        if keys != sorted(keys):
            raise RunError("run is not sorted by key")
    out = []
    for run in runs:
        out.extend(run)
    out.sort(key=lambda kv: kv[0])  # stable: older runs stay first on ties
    return out


def compact(runs, drop_tombstones=True):
    raise NotImplementedError("stretch goal: newest record per key, tombstones dropped")


def merge_iter(runs):
    raise NotImplementedError("stretch goal: lazy k-way merge using a heap")

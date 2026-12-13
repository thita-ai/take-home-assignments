"""Loading delimited text into typed rows, the way a bulk-load step does. Standard library only.

`schema` is a list of (column_name, type_name) with type_name in {"int", "float", "str"}.

Baseline: split each line on commas, cast by schema, and return (good_rows, rejects). A reject is (line_number, reason).
Stretch: quoted fields that contain commas, an `on_error_limit` that aborts the load, and a summary report.
"""


class LoadAborted(Exception):
    pass


CASTS = {"int": int, "float": float, "str": str}


def load(lines, schema, on_error_limit=None):
    good, rejects = [], []
    for n, line in enumerate(lines, 1):
        parts = line.rstrip("\n").split(",")
        if len(parts) != len(schema):
            rejects.append((n, f"expected {len(schema)} fields, got {len(parts)}"))
            continue
        try:
            row = {name: CASTS[t](v) for (name, t), v in zip(schema, parts)}
        except ValueError as e:
            rejects.append((n, f"bad value: {e}"))
            continue
        good.append(row)
    return good, rejects


def summarize(good, rejects):
    raise NotImplementedError("stretch goal: a one-line summary such as '3 loaded, 1 rejected (line 4)'")

"""Find records that probably describe the same person.

A record is a dict: {"id": str, "name": str, "email": str}.
`find_duplicates` returns a sorted list of pairs (id_a, id_b) with id_a < id_b, each pair once.
"""


def find_duplicates(records):
    """Baseline: two records match when their email strings are identical."""
    pairs = []
    for i, a in enumerate(records):
        for b in records[i + 1:]:
            if a["email"] == b["email"]:
                pairs.append(tuple(sorted((a["id"], b["id"]))))
    return sorted(pairs)

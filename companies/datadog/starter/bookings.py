"""Meeting-room booking checker skeleton. Original practice code, not any company's assignment.

Line format, one booking per line:
    <room> <HH:MM start> <HH:MM end> <owner>        e.g.  "atlas 09:00 10:30 priya"
Times are on one day. Intervals are half-open: a booking ending at 10:00 and one starting at 10:00 do not overlap.
"""
import re

LINE = re.compile(r"^(\S+) ([01]\d|2[0-3]):([0-5]\d) ([01]\d|2[0-3]):([0-5]\d) (\S+)$")


def parse(line):
    """Return {"room", "start", "end", "owner"} (minutes since midnight) or None for malformed lines,
    including a booking whose end is not after its start."""
    m = LINE.match(line.strip())
    if not m:
        return None
    room, sh, sm, eh, em, owner = m.groups()
    start, end = int(sh) * 60 + int(sm), int(eh) * 60 + int(em)
    if end <= start:
        return None
    return {"room": room, "start": start, "end": end, "owner": owner}


def booked_minutes(lines):
    """Total booked minutes per room. Malformed lines are skipped, not fatal.

    Baseline: sums every booking, so overlapping bookings are double counted.
    TODO (requirement 3): count each minute of a room once.
    """
    out = {}
    for line in lines:
        rec = parse(line)
        if rec:
            out[rec["room"]] = out.get(rec["room"], 0) + rec["end"] - rec["start"]
    return out


def conflicts(lines):
    """TODO (requirement 2): overlapping bookings in the same room, as (room, i, j) with i < j
    being the 0-based positions of the two lines in the input, sorted."""
    return []


def peak_occupancy(lines):
    """TODO (requirement 4): (max_concurrent_bookings, [(start, end), ...]) across all rooms, listing the
    maximal intervals during which that maximum holds. Empty input returns (0, [])."""
    return (0, [])

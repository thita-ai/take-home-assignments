"""Re-order a plain-text release-notes file.

Input lines look like `[component] severity: message`. Output groups entries by component (alphabetical),
and inside a component sorts by severity (high, medium, low), keeping the original order for equal severity.
Blank lines and lines starting with `#` are ignored.
"""
import re

LINE = re.compile(r"^\[(?P<component>[^\]]+)\]\s+(?P<severity>high|medium|low):\s*(?P<msg>.+)$")
RANK = {"high": 0, "medium": 1, "low": 2}


class BadLine(ValueError):
    pass


def parse(text):
    entries = []
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = LINE.match(line)
        if not m:
            raise BadLine("line %d: %r" % (n, raw))
        entries.append((m["component"], m["severity"], m["msg"]))
    return entries


def regroup(text):
    entries = parse(text)
    by = {}
    for comp, sev, msg in entries:
        by.setdefault(comp, []).append((sev, msg))
    out = []
    for comp in sorted(by):
        out.append("## " + comp)
        for sev, msg in sorted(by[comp], key=lambda e: RANK[e[0]]):
            out.append("- %s: %s" % (sev, msg))
    return "\n".join(out) + ("\n" if out else "")

#!/usr/bin/env python3
"""Regenerate the company index in README.md from companies/*/README.md front matter (+ data/companies.csv for volume order).

Run from anywhere: python3 scripts/build_index.py [--check]. --check exits 1 if README.md is out of date."""
import csv, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- INDEX:START -->", "<!-- INDEX:END -->"
BLOG = "https://thita.ai/blog/take-homes/{slug}-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes"


def front(path):
    m = re.match(r"^---\n(.*?)\n---\n", path.read_text(), re.S)
    out = {}
    for line in (m.group(1) if m else "").splitlines():
        k, _, v = line.partition(":")
        out[k.strip()] = v.strip().strip('"')
    return out


def order():
    p = ROOT / "data" / "companies.csv"
    if not p.exists():
        return {}
    return {r["slug"]: i for i, r in enumerate(csv.DictReader(open(p)))}


def table():
    rank = order()
    rows = []
    dirs = [d for base in ("companies", "no-public-report") if (ROOT / base).exists() for d in (ROOT / base).iterdir()]
    for d in sorted(dirs):
        if d.name.startswith("_") or not (d / "README.md").exists():
            continue
        f = front(d / "README.md")
        rows.append((rank.get(d.name, 10**6), f"{d.parent.name}/{d.name}", f))
    # Companies with no public take-home report go last.
    rows.sort(key=lambda r: (r[1].startswith("no-public-report/"), r[0], r[1]))
    lines = ["| Company | Reported format | Time box | Starter | Blog |", "|---|---|---|---|---|"]
    for _, rel, f in rows:
        slug = rel.split("/", 1)[1]
        starter = "[yes](%s/starter)" % rel if (ROOT / rel / "starter").exists() else ""
        fmt = f.get("reported_format", "unknown").replace("|", "/")
        lines.append(f"| [{f.get('company', slug)}]({rel}) | {fmt} | {f.get('time_box', 'unknown').replace('|', '/')} | "
                     f"{starter} | [post]({BLOG.format(slug=slug)}) |")
    return f"{START}\n\n{len(rows)} companies.\n\n" + "\n".join(lines) + f"\n\n{END}"


def main():
    readme = ROOT / "README.md"
    text = readme.read_text()
    new = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: table(), text, flags=re.S)
    if "--check" in sys.argv:
        sys.exit(0 if new == text else 1)
    readme.write_text(new)
    print("index updated")


if __name__ == "__main__":
    main()

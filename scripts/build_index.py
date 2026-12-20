#!/usr/bin/env python3
"""Regenerate the company index in README.md from companies/*/README.md front matter (+ data/companies.csv for volume order).

Also keeps the worked-solution links in step with data/solutions.csv (slug,access): a Solution column in the index,
and one line under "## Practice assignment" in each company README whose solution is published on thita.ai.

Run from anywhere: python3 scripts/build_index.py [--check]. --check exits 1 if anything is out of date."""
import csv, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- INDEX:START -->", "<!-- INDEX:END -->"
SOL_START, SOL_END = "<!-- SOLUTION:START -->", "<!-- SOLUTION:END -->"
BLOG = "https://thita.ai/blog/take-homes/{slug}-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes"
SOLUTION = "https://thita.ai/take-home-assignments/{slug}?utm_source=github&utm_medium={medium}&utm_campaign=take_homes_solutions"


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


def solutions():
    """slug -> 'free' | 'paid' for companies whose worked solution is published."""
    p = ROOT / "data" / "solutions.csv"
    if not p.exists():
        return {}
    return {r["slug"]: r["access"] for r in csv.DictReader(open(p))}


def solution_cell(slug, sols):
    if slug not in sols:
        return ""
    return f"[{'free' if sols[slug] == 'free' else 'paid'}]({SOLUTION.format(slug=slug, medium='readme')})"


def solution_block(slug, access):
    note = "free" if access == "free" else "on Thita.ai paid plans"
    url = SOLUTION.format(slug=slug, medium="company_readme")
    return (f"{SOL_START}\n**Worked solution** (the approach, tested code, diagrams and review-call questions; {note}): "
            f"[thita.ai/take-home-assignments/{slug}]({url})\n{SOL_END}")


def company_dirs():
    for base in ("companies", "no-public-report"):
        if (ROOT / base).exists():
            for d in sorted((ROOT / base).iterdir()):
                if not d.name.startswith("_") and (d / "README.md").exists():
                    yield d


def company_readme_text(d, sols):
    """The README with its solution block removed, then re-added under "## Practice assignment" if published."""
    text = (d / "README.md").read_text()
    new = re.sub(re.escape(SOL_START) + ".*?" + re.escape(SOL_END) + r"\n\n", "", text, flags=re.S)
    if d.name in sols:
        new = re.sub(r"(## Practice assignment\n\n(?:\*[^\n]*\*\n\n)?)",
                     lambda m: m.group(1) + solution_block(d.name, sols[d.name]) + "\n\n", new, count=1)
    return text, new


def table(sols):
    rank = order()
    rows = []
    for d in company_dirs():
        rows.append((rank.get(d.name, 10**6), f"{d.parent.name}/{d.name}", front(d / "README.md")))
    # Companies with no public take-home report go last.
    rows.sort(key=lambda r: (r[1].startswith("no-public-report/"), r[0], r[1]))
    lines = ["| Company | Reported format | Time box | Starter | Blog | Solution |", "|---|---|---|---|---|---|"]
    for _, rel, f in rows:
        slug = rel.split("/", 1)[1]
        starter = "[yes](%s/starter)" % rel if (ROOT / rel / "starter").exists() else ""
        fmt = f.get("reported_format", "unknown").replace("|", "/")
        lines.append(f"| [{f.get('company', slug)}]({rel}) | {fmt} | {f.get('time_box', 'unknown').replace('|', '/')} | "
                     f"{starter} | [post]({BLOG.format(slug=slug)}) | {solution_cell(slug, sols)} |")
    return f"{START}\n\n{len(rows)} companies.\n\n" + "\n".join(lines) + f"\n\n{END}"


def main():
    sols = solutions()
    readme = ROOT / "README.md"
    text = readme.read_text()
    new = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: table(sols), text, flags=re.S)
    stale = [(d, n) for d in company_dirs() for t, n in [company_readme_text(d, sols)] if t != n]
    if "--check" in sys.argv:
        sys.exit(0 if new == text and not stale else 1)
    readme.write_text(new)
    for d, n in stale:
        (d / "README.md").write_text(n)
    print(f"index updated; {len(stale)} company README(s) updated")


if __name__ == "__main__":
    main()

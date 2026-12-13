#!/usr/bin/env python3
"""Switch the thita.ai links in this repo between "live" and "predeploy".

    python3 scripts/links_mode.py --predeploy   # links that work today (the blog posts and /jobs 404 until the site deploys)
    python3 scripts/links_mode.py --live        # the real links (restores exactly what predeploy changed)
    python3 scripts/links_mode.py --status      # report which mode the files are in; exit 1 if mixed

live:       https://thita.ai/blog/take-homes/<slug>-take-home-assignment?utm_...
            https://thita.ai/jobs?utm_...
predeploy:  https://thita.ai/blog?utm_...&take_home=<slug>      (the blog index loads; the slug is kept so --live can restore it)
            https://thita.ai?utm_...&dest=jobs                  (the home page loads)

Both directions are exact inverses and idempotent. Commit in live mode: run --live before `git commit`, and run
`python3 scripts/build_index.py --check` afterwards.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", *sorted((ROOT / "companies").glob("*/README.md")), *sorted((ROOT / "no-public-report").glob("*/README.md"))]

LIVE_BLOG = re.compile(r"https://thita\.ai/blog/take-homes/([a-z0-9-]+)-take-home-assignment\?([^)\s\"]*)")
LIVE_JOBS = re.compile(r"https://thita\.ai/jobs\?([^)\s\"]*)")
PRE_BLOG = re.compile(r"https://thita\.ai/blog\?([^)\s\"]*?)&take_home=([a-z0-9-]+)(?=[)\s\"]|$)")
PRE_JOBS = re.compile(r"https://thita\.ai\?([^)\s\"]*?)&dest=jobs(?=[)\s\"]|$)")


def to_predeploy(text):
    text = LIVE_BLOG.sub(lambda m: f"https://thita.ai/blog?{m.group(2)}&take_home={m.group(1)}", text)
    return LIVE_JOBS.sub(lambda m: f"https://thita.ai?{m.group(1)}&dest=jobs", text)


def to_live(text):
    text = PRE_BLOG.sub(lambda m: f"https://thita.ai/blog/take-homes/{m.group(2)}-take-home-assignment?{m.group(1)}", text)
    return PRE_JOBS.sub(lambda m: f"https://thita.ai/jobs?{m.group(1)}", text)


def counts():
    live = pre = 0
    for f in FILES:
        t = f.read_text()
        live += len(LIVE_BLOG.findall(t)) + len(LIVE_JOBS.findall(t))
        pre += len(PRE_BLOG.findall(t)) + len(PRE_JOBS.findall(t))
    return live, pre


def main(argv):
    if len(argv) != 2 or argv[1] not in ("--predeploy", "--live", "--status"):
        print(__doc__)
        return 2
    if argv[1] != "--status":
        fn = to_predeploy if argv[1] == "--predeploy" else to_live
        changed = 0
        for f in FILES:
            old = f.read_text()
            new = fn(old)
            if new != old:
                f.write_text(new)
                changed += 1
        print(f"{argv[1][2:]}: rewrote {changed} files")
    live, pre = counts()
    mode = "live" if pre == 0 else "predeploy" if live == 0 else "mixed"
    print(f"{live} live links, {pre} predeploy links: {mode}")
    return 1 if mode == "mixed" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

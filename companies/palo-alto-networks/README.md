---
company: Palo Alto Networks
slug: palo-alto-networks
reported_format: "Take-home or timed Codility tests, then a review interview on your code; formats vary by office, with multi-day projects for some roles"
time_box: "three days in a Dec 2020 report; a 48-hour project for a data engineer (undated); timed Codility in Jul 2022"
last_reviewed: 2026-12-13
---

# Palo Alto Networks take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/palo-alto-networks](https://thita.ai/take-home-assignments/palo-alto-networks?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a command-line log analyser for network connection logs. Each line has a timestamp, source IP, destination IP, port and action. Report the top talkers, detect a source that connects to many distinct ports in a short window (a possible scan), and print results sorted deterministically.

### Requirements

1. Parse robustly: skip and count malformed lines.
2. Scan detection with a configurable window and port threshold.
3. Command-line arguments for input file, window, threshold and sort order.
4. Tests and `NOTES.md`; design so that adding a new detector is a small change.

### Stretch goals

- Stream a file larger than memory.
- Add a second detector (many failed connections) via the same interface.
- Output JSON as well as text.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Detection matches hand-built cases at the threshold |
| Design | Detectors pluggable, parsing separate |
| Tests | Malformed lines and window edges |
| Extensibility | A follow-up change takes minutes |

### Time box

Four hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Expect a review interview where you change your own code live; keep it simple to extend.
2. Support command-line arguments from the start with `argparse`.
3. Sort outputs deterministically so results are reproducible.
4. Handle malformed input without crashing.
5. Mind the clock: timed Codility and multi-day tasks both appear in reports.
6. Know the security basics behind the task, such as ports, scans and hashes.
7. Ask which format applies to your office and role.

## What candidates report

Several reviewers describe a take-home or timed test followed by an interview that reviews it. The format varies a lot by office and role, with the most reports from Tel Aviv.

| | |
|---|---|
| Roles | Junior and senior software engineer, data engineer, product manager (adjacent) |
| Stack | Python for a Dec 2020 Tel Aviv task; Codility language of choice elsewhere |
| Time box | Three days (Dec 2020); timed Codility (Jul 2022); 48 hours for a data engineering project (undated) |
| Deliverable | Code that you extend during a review; a presentation for some roles |
| How it is graded | Unknown; reviews describe follow-up changes and fixes during a review |

A junior engineer on one team (Dec 2020) got three days for a task that checked a file hash against a threat-intelligence
service, then a follow-up change adding command-line arguments and sorting. A Jul 2022 Tel Aviv candidate had a timed
Codility assignment and then a review interview about adding features. A senior engineer (Aug 2025) was emailed a home
task about grouping words and later asked to fix things in a review. A North American report mentions a company-provided
tools setup, and a data engineer had a 48-hour project to build an AI-powered application with a presentation.

Caveats: every item is a single anonymous report that we saw only as a search snippet; no official Palo Alto Networks
page describes the process. The strongest report is from Tel Aviv, and the formats differ by office and role, so
confidence is low.

### Sources

- [Glassdoor interview reviews for Palo Alto Networks (listing)](https://www.glassdoor.com/Interview/Palo-Alto-Networks-Interview-Questions-E115142.htm), seen via search, read 2026-12-13, reviews dated Dec 2020 (junior engineer, three-day Python task), Jul 2022 (Tel Aviv, Codility plus review) and Aug 2025 (senior engineer, home task and fixes in a review); individual review pages not confirmed, so no review IDs are cited
- [Interview Query: Palo Alto Networks data engineer guide](https://www.interviewquery.com/guides/palo-alto-networks-data-engineer), read 2026-12-13 (page did not load, HTTP 429; search snippet only, undated): data engineering loop and the 48-hour project

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/palo-alto-networks-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

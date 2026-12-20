---
company: Bloomberg
slug: bloomberg
reported_format: "No public take-home report found; candidates describe a recruiter call, HackerRank-style coding and live coding rounds"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Bloomberg take-home assignment

## Practice assignment

*No public take-home has been reported for Bloomberg; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/bloomberg](https://thita.ai/take-home-assignments/bloomberg?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a streaming quote aggregator. Quotes arrive as (symbol, price, size, timestamp). Maintain per-symbol volume-weighted average price over a sliding time window, and report the top movers by percentage change since the window's first quote.

### Requirements

1. Sliding window by timestamp with amortised constant-time updates.
2. VWAP computed without floating-point drift (use integers or fractions).
3. Out-of-order quotes within a stated tolerance are handled; older ones are dropped and counted.
4. Tests plus `NOTES.md` on complexity and memory.

### Stretch goals

- Top-k movers using a heap that tolerates changing values.
- Multiple symbols updated concurrently with a lock you justify.
- Replay a recorded feed and compare against a slow reference implementation.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Matches a brute-force reference on random feeds |
| Efficiency | Window maintained incrementally |
| Tests | Out-of-order, empty window, one symbol |
| Notes | Honest about memory and ordering assumptions |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Do not prepare a take-home first; prepare for timed coding and live problem solving.
2. Practise strings, big-number arithmetic and sliding windows; candidates name them.
3. State complexity before coding.
4. Write a brute-force reference and compare, as a habit.
5. Talk through trade-offs; interviews are live.
6. Be ready for a hiring manager conversation about past work.
7. Ask the recruiter for the format and length of each round.

## What candidates report

We found no public report of a Bloomberg engineering take-home as of December 2026. Reports describe an online coding test, live coding rounds and a hiring manager interview.

| | |
|---|---|
| Roles | Software engineer, senior software engineer (London and other offices; we could confirm only London) |
| Stack | Unknown |
| Time box | About one hour for a HackerRank-hosted interview in one report |
| Deliverable | Solved coding problems |
| How it is graded | Unknown |

Exponent's guide (updated November 2026) describes four to five rounds including two coding interviews, a recruiter interview and a hiring manager interview. Exponent also says some online applicants report a short automated coding test first, while campus and referral candidates often skip it. Questions named by candidates (undated snippets) include a longest-substring problem, a Candy Crush style algorithm question in London and adding two big numbers.

### Sources

- [Exponent: Bloomberg software engineer interview guide, published 22 July 2026, updated 19 November 2026](https://www.tryexponent.com/guides/bloomberg-software-engineer-interview), read 2026-12-13 (page loaded): four to five rounds (two coding interviews of roughly 60 minutes, a recruiter interview, a hiring manager interview); campus and referral candidates often skip an online assessment, while some who apply online report a short automated coding test first; no take-home mentioned
- [Glassdoor interview reviews for Bloomberg, software engineer, seen via search, December 2026](https://www.glassdoor.com/Interview/Bloomberg-Interview-Questions-E3096.htm), read 2026-12-13 (listing page; the review date was not visible): a HackerRank-hosted one-hour interview
- [Taro: Bloomberg interview experiences](https://www.jointaro.com/interviews/companies/bloomberg-lp/), read 2026-12-13 (listing; individual pages returned HTTP 429, so snippets only): a software engineer, London report dated 22 July 2025 (live coding) and a senior software engineer report dated 19 March 2026 (negative); dates come from the report titles

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/bloomberg-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

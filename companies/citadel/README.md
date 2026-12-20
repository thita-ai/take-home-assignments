---
company: Citadel
slug: citadel
reported_format: "A timed HackerRank online assessment of two coding problems (60 to 75 minutes), then a phone interview and coding rounds; no take-home found"
time_box: "60 to 75 minutes for the online assessment, per several reports"
last_reviewed: 2026-12-13
---

# Citadel take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/citadel](https://thita.ai/take-home-assignments/citadel?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Process a stream of market data events for several symbols. Each event is a trade (symbol, price in integer ticks, quantity, timestamp in microseconds). Build a component that, as each event arrives, can answer the volume-weighted average price over the trailing window of a configurable length, for any symbol.

### Requirements

1. `on_trade(symbol, price, qty, ts)` and `vwap(symbol, now)` returning an exact rational or a value rounded by a documented rule, or `None` for an empty window.
2. Events arrive in non-decreasing timestamp order per symbol, but different symbols interleave.
3. A trade older than the window is dropped from the sums when it expires; amortised cost per event is constant.
4. Late events (timestamp lower than the last for that symbol) are rejected with a typed error and counted.
5. Keep the sums in integers; no floating point accumulation.
6. Tests against a naive recomputation over a seeded random stream, and a boundary test at exactly the window edge.

### Stretch goals

- A merge function that takes two already-sorted event feeds and yields one ordered stream.
- Min, max and last price in the window, in constant amortised time, with monotonic deques.
- A bounded memory mode that fails loudly instead of growing forever.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Matches the naive version on random data; window edge is exact |
| Efficiency | Amortised constant work per event; no rescans of the window |
| Numerics | Integers throughout; documented rounding |
| Tests | Seeded random comparison, empty window, rejected late event |
| Communication | Notes explain the invariant of the running sums |

### Time box

Ninety minutes for the core; this is longer than the reported assessments on purpose.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`. Then re-solve a trimmed version in 30 minutes to match the pace of an online assessment.

## How to stand out

1. Practise two problems in about an hour, including a hard one, because that is the reported shape.
2. Know a cache with a custom eviction rule cold: map plus linked list for LRU, frequency buckets for LFU.
3. Be able to write a thread-safe counter and say which lock or atomic you chose and why.
4. After the assessment, prepare to discuss your experience and projects in the phone call.
5. Work through grids and graph traversal with obstacles quickly and correctly.
6. Keep an eye on complexity in every answer and say it aloud.

## What candidates report

We found no take-home for Citadel. The reports we saw describe a short, hard HackerRank assessment, then live interviews. This page is about Citadel, the hedge fund and investment firm; Citadel Securities is a separate firm with its own Glassdoor pages, and we did not use its reports. We give an original practice task on streaming market data, in line with the firm's domain.

| | |
|---|---|
| Roles | Software engineer and software engineer intern (Glassdoor, 1point3acres, PracHub, Jointaro, 2023 to 2025) |
| Stack | HackerRank; language of your choice in the reports we read |
| Time box | 60 minutes for two questions in one report; 65 minutes for interns in another; 75 minutes for two questions in a December 2025 report |
| Deliverable | Two coding solutions on the platform |
| How it is graded | Unknown; automated tests are implied by the platform |

One candidate says they applied online, got a HackerRank assessment within two weeks and faced two questions in 60 minutes, one medium and one hard in LeetCode terms. A December 2025 report lists two questions in 75 minutes. Reported topics include breadth-first search on a maze with obstacles, an LRU or LFU cache with a custom eviction rule and a thread-safe shared counter. After the assessment, one candidate describes a phone interview about experience, coding rounds and open-ended questions. Search snippets only.

### Sources

- [Citadel software engineer interview experience, HackerRank OA, PracHub](https://prachub.com/interview-experiences/citadel-software-engineer-interview-experience-hackerrank-oa-two-coding-problems-in-75-minutes), undated, seen via search 2026-12-13 (snippet only): two problems in 75 minutes
- [Citadel software engineer intern online assessment overview, 1point3acres](https://www.1point3acres.com/interview/thread/976832), undated, seen via search 2026-12-13 (snippet only): HackerRank with two problems and a time limit of about an hour
- [Glassdoor listing: Citadel interview review, Glassdoor](https://www.glassdoor.com/Interview/Citadel-Interview-Questions-E14937.htm), review date not shown in the snippet, seen via search 2026-12-13 (snippet only; page returned 403): online assessment, phone interview, coding rounds, open-ended questions

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/citadel-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

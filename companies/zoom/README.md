---
company: Zoom
slug: zoom
reported_format: "Varies: a short C++ take-home, a 4-hour coding test, a large project with a team presentation, or a CodeSignal online assessment"
time_box: "45 minutes to 4 hours reported (reviews, mostly undated); a third-party guide says 4-6 hours for some senior roles"
last_reviewed: 2026-12-13
---

# Zoom take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/zoom](https://thita.ai/take-home-assignments/zoom?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a `TTLCache` class: `get(key, loader)` returns a cached value if it is younger than the time-to-live, otherwise calls
`loader(key)`, stores the result and returns it. It must be safe when many threads call it at once, with an injectable clock
for tests.

### Requirements

1. Entries expire after the TTL, measured with the injected clock.
2. Single flight: if many threads ask for the same missing key at once, `loader` runs once and they all get the result.
3. If `loader` raises, nothing is cached and every waiting thread sees the error.
4. A maximum size with least-recently-used eviction.
5. A stress test with real threads and a short `NOTES.md` on your locking choices.

### Stretch goals

- Per-key locks so unrelated keys never wait on each other, and a measurement showing the difference from one big lock.
- A background-refresh option that serves a stale value while one thread reloads.
- Hit, miss and eviction counters you can read back in tests.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Invariants hold under many threads: size cap, one load per key, no cached failures |
| Design | A clear locking story and an injectable clock |
| Tests | Deterministic where possible, a repeated stress test where not |
| Efficiency | Measured, not guessed |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create `solution/` with `tests/` and run `python3 -m unittest discover -s tests -v`.

## How to stand out

## How to stand out

1. State your concurrency invariants before writing code.
2. Test with real threads and repeat the test many times.
3. Know which exact operations need to be atomic and keep locks small.
4. Mention the cost of your locking approach and how you measured it.
5. If the role is C++, show RAII and avoid raw locks.
6. Practise a timed online assessment too; formats differ by team.
7. Be able to explain your design in five clear minutes, since one reported project ended in a team presentation.

## What candidates report

Zoom reports are mixed and mostly undated: the reviews we saw span roughly 2021 to late 2025, and take-homes appear in
some reviews, online assessments in others. We found no official description and could read only one third-party guide.

| | |
|---|---|
| Roles | Software engineer; client engineer (security and cryptography); ML and platform roles per a guide |
| Stack | C++ in one report; unknown elsewhere |
| Time box | 45 minutes (a C++ class with threads), 4 hours (a sorting task), a large project over weeks (one report) |
| Deliverable | Code verified by test cases; one candidate presented a project to a team of 10-15 |
| How it is graded | Test cases, thread management and efficiency in one report; otherwise unknown |

A reviewer from late 2025 described a CodeSignal assessment with an unproctored option while saying that activity was still
tracked. The techinterview.org guide (published 23 April 2026, third party) says take-homes are used for some senior and
staff roles, run 4 to 6 hours on realistic engineering work, and for ML roles often involve a small model or evaluation
harness, for platform roles a small API service. Regular loops reportedly include an algorithms round, a technical round
and a design round. We could not read any Zoom page, and no review's date is confirmed except where stated.

### Sources

- [Glassdoor interview listing for Zoom, Glassdoor](https://www.glassdoor.com/Interview/Zoom-Communications-Interview-Questions-E924644.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): a 45-minute C++ take-home (client software engineer, security and cryptography; listing undated); a 4-hour coding test and a large project with a team presentation; a CodeSignal assessment described as late 2025
- [techinterview.org: Zoom interview guide 2026](https://www.techinterview.org/companies/zoom/), read 2026-12-13 (page loaded; published 2026-04-23, updated 2026-07-12; third-party): 4-6 hour take-home for some senior and staff roles

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/zoom-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

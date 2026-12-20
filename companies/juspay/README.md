---
company: Juspay
slug: juspay
reported_format: "Online DSA tests plus a hackathon-style or machine coding round (sometimes a day long), then technical interviews on trees, graphs and multithreading"
time_box: "a one-day or multi-day hackathon round (reports); unknown otherwise"
last_reviewed: 2026-12-13
---

# Juspay take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/juspay](https://thita.ai/take-home-assignments/juspay?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a thread-safe, size-bounded cache that loads missing values through a supplied loader function, with "single-flight" loading: if several threads ask for the same missing key at once, the loader runs once and every caller gets the result. Evict the least recently used entry when the cache is full. Use any language that supports threads.

### Requirements

1. Operations: `get(key)` (loads on a miss), `invalidate(key)` and `size()`.
2. Concurrent requests for the same missing key call the loader exactly once; a loader that raises is not cached and the error reaches every waiting caller.
3. Requests for different keys must not wait for each other's loaders. Do not hold one lock across a loader call.
4. A stress test with at least eight threads performing random gets and invalidates that checks at the end that size never exceeded the capacity and each loaded value was returned to the right key.
5. README: your invariants, your locking order, and why it cannot deadlock.

### Stretch goals

- Add a per-entry time-to-live using an injected clock.
- Measure throughput with 1, 2, 4 and 8 threads.
- Add a `refresh(key)` that reloads in the background while readers keep seeing the old value.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | One load per key under concurrency; capacity respected after stress |
| Design | Loader never called under the global lock; clear lock ordering |
| Tests | Single-thread cases plus the stress test and a loader that fails |
| Communication | Deadlock-freedom argument in plain words |

### Time box

Four hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- 20 threads asking for one missing key call the loader once;
- a failing loader leaves no entry behind and the next call tries again;
- the stress test finishes without hanging and the final invariant check passes;
- your README states the order in which locks are taken.

## How to stand out

1. Ask whether your round is an online test, a hackathon or a live machine coding session. Reports mention all of them.
2. Be strong on trees and graphs; reports show them repeatedly across rounds.
3. Prepare for the follow-up: the same problem is extended later, for example with multi-threading. Write code that is easy to modify.
4. Know concurrency primitives and be able to reason without the library's mutexes, as one report required.
5. Show clean modular code and idempotent operations in transactional parts; a guide stresses both.
6. Write a stress test for any concurrent code and run it.
7. Prepare to explain your invariants aloud; reports describe interviewers probing them.

## What candidates report

Juspay candidates describe a hackathon or machine coding style round on top of DSA tests, with tree and concurrency themes. Reports vary by year and no official page describes it.

| | |
|---|---|
| Roles | SDE, backend, intern and product support reports |
| Stack | Functional programming languages are associated with the company, but reports describe language-agnostic problems; confirm with your recruiter |
| Time box | A one-day hackathon round or multi-day task in some reports |
| Deliverable | Working code for a tree-based problem (as reported), then follow-up modifications in interviews |
| How it is graded | Not published; one third-party guide stresses clean modular code, separation of concerns and idempotency |

**What recurs.** Reports mention online tests on graphs and trees, a hackathon-style round whose part A was a tree question (April 2026 Glassdoor review), and later rounds that extend the same problem. A May 2025 on-campus candidate was asked to add granular locking to a tree problem for a multi-core machine without built-in mutexes or semaphores.

**What is one report.** A 2026 guide describes four rounds including a machine-coding stage focused on separation of concerns and idempotency in transactional systems; it is a third-party blog. One candidate wrote a very negative account of an on-campus intern process. Glassdoor rates SDE difficulty about three out of five from 27 ratings; we do not rely on that.

### Sources

- [Juspay interview experience (GUVI blog)](https://www.guvi.in/blog/juspay-interview-experience/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): third-party four-round outline with machine coding
- [Glassdoor interview reviews for Juspay](https://www.glassdoor.co.uk/Interview/JUSPAY-Interview-E1102352.htm), seen via search snippets 2026-12-13, individual reviews undated: hackathon round and tree question
- [LeetCode Discuss posts for Juspay](https://leetcode.com/discuss/interview-experience?query=Juspay), seen via search snippets 2026-12-13, specific post not re-confirmed (dated 2025; listing page linked, not the post): candidate account of a hackathon-style process (post: Juspay interview experience, on-campus intern 2025 (LeetCode discuss))

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/juspay-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Akamai
slug: akamai
reported_format: "Mixed anecdotes: a long Python home exam (over six hours, one report), a 24-hour home assignment (one report), an online coding or multiple-choice assessment, and live coding"
time_box: "Reports range from a 24-hour deadline to over six hours of work; no official figure"
last_reviewed: 2026-12-13
---

# Akamai take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/akamai](https://thita.ai/take-home-assignments/akamai?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write an in-process model of an edge cache. Requests for objects arrive with a key, a size in bytes, and a "time to live" chosen by the origin. The cache has a byte capacity. When it is full it evicts the least recently used objects. Objects can be tagged, and an operator can purge every object with a given tag.

### Requirements

1. `get(key, now, fetch_origin)` returns a cached object if it is still fresh, otherwise calls `fetch_origin(key)` and stores the result. Time is passed in, never read from the system clock.
2. Capacity is in bytes. Insert evicts least-recently-used objects until the new object fits. An object larger than the whole cache is served but not stored.
3. `purge_tag(tag)` removes every object with that tag and returns how many were removed.
4. Concurrent misses for one key (simulated as a list of requests with the same timestamp) cause one origin fetch, not several.
5. Counters for hits, misses, evictions, expirations and origin fetches.
6. Unit tests for expiry on the exact boundary, eviction order, a too-large object and tag purge.

### Stretch goals

- Stale-while-revalidate: serve an expired object once while a refresh is recorded as pending.
- Negative caching: remember a failed origin fetch for a short, separate TTL.
- A tiny command-line replay tool that reads a request log and prints the hit ratio.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Boundaries on TTL and capacity are exact and tested |
| Data structures | O(1) get and evict; tag index kept in sync on eviction and expiry |
| Determinism | No wall clock; every test is repeatable |
| Tests | Eviction order, coalesced misses, purge after eviction |
| Notes | States what changes for multiple threads or multiple cache nodes |

### Time box

Four hours. If a real assignment gives you 24 hours, still cap yourself and write down what you cut.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask early whether it is a home task, an online assessment or live coding. The reports above differ.
2. If the language is open, pick the one you can test fastest; one report mentions Python.
3. Confirm the deadline in writing and decide your own stopping point, since one report mentions more than six hours.
4. Keep time out of the logic. Passing a clock into the code makes edge cases testable.
5. Put a short design note first: data structures, invariants, what you did not build.
6. Be ready to talk about networks and operating-system basics; one report mentions a multiple-choice test on them.
7. Ask what happens next and when. Two reviewers describe long silences after a task.

## What candidates report

Akamai does not publish how it assesses engineers, and the few candidate reports that mention a home task disagree with each other. This page keeps them as separate claims and gives an original practice task built around what Akamai is known for: serving content from a cache at the edge.

| | |
|---|---|
| Roles | Software Engineer and Software Engineer II (Glassdoor); an SDE online assessment (Glassdoor) |
| Stack | Python for one home exam and for live exercises; otherwise not stated |
| Time box | One reviewer says the exam took over six hours; another says the assignment had a 24-hour deadline |
| Deliverable | Not described in the snippets we saw |
| How it is graded | Unknown |

One Software Engineer II reviewer describes a long home exam in Python that took more than six hours, followed by weeks without a reply. A different Software Engineer reviewer received a home assignment with a 24-hour deadline and was later put on hold. Other reviewers describe an online assessment of coding and problem solving before two technical rounds, a multiple-choice test covering machine learning, operating systems, networks and databases, and live coding with Python or algorithm questions. We saw search snippets only and found no official Akamai description.

### Sources

Note: Glassdoor returned HTTP 403, so Glassdoor claims come from search snippets we could not open in full. We do not link individual reviews because we could not confirm which one holds which claim; Glassdoor is cited as interview listings, seen via search in December 2026. Review dates are given where a snippet showed one and are otherwise undated.

- [Glassdoor interview listing for Akamai, Glassdoor](https://www.glassdoor.com/Interview/Akamai-Interview-Questions-E9219.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): long Python home exam, then a long silence (Software Engineer II, home exam over six hours); short-deadline assignment and later hold (home assignment, 24-hour deadline); online coding assessment followed by two technical rounds (SDE online assessment)
- [Akamai software engineer interview guide, PracHub](https://prachub.com/interview-guide/akamai-software-engineer-interview-questions-guide-2026), undated, seen via search 2026-12-13 (snippet only): third-party prep guide, not used for any factual claim here beyond its existence

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/akamai-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

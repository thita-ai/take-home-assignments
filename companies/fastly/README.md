---
company: Fastly
slug: fastly
reported_format: "Older take-homes reported in Glassdoor snippets (2 days for a 2020 Tokyo role); a Fastly engineering director publicly advocates code review assignments instead (LeadDev, July 2023)"
time_box: "2 days (2020 support role report); code review assignment about 2 hours"
last_reviewed: 2026-12-13
---

# Fastly take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/fastly](https://thita.ai/take-home-assignments/fastly?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Part A: implement a thread-safe connection pool. `Pool(factory, max_size, clock)` hands out connections with `acquire(timeout)` and takes them back with `release(conn)`. It creates connections lazily up to `max_size`, blocks callers when all are in use, raises a timeout error if none frees up in time, and discards a released connection that a `healthy(conn)` check rejects (the next acquire creates a fresh one). Part B: review a flawed pool of roughly 150 lines (write one yourself with planted flaws, or swap with a friend), listing every defect you find before running anything.

### Requirements

1. The pool never creates more than `max_size` connections, even under many threads.
2. Waiters time out using the injected clock, and a released connection goes to a waiting caller rather than being dropped.
3. A test with threads proving the size cap and the timeout.
4. `NOTES.md`: your review findings, ranked, with the line and the failure for each.

### Stretch goals

- Idle connections are closed after a time-to-live.
- Fair ordering: waiters are served first come, first served.
- `close()` that wakes every waiter with an error.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Concurrency | The size cap and timeouts hold under many threads |
| Review | Real defects, ranked by impact |
| Design | Locks held for the shortest time possible |
| Communication | Failure scenarios described concretely |

### Time box

Two hours for the review, the length given in a search summary of the slides, plus an hour for Part A.

### How to submit to yourself

Run the thread test many times to see if it is flaky; a flaky concurrency test is a failing one. Also check that no connection leaks when `acquire` times out.

## How to stand out

1. Practise reading unfamiliar code for defects within a strict time limit.
2. Rank findings by impact so the reviewer sees judgment.
3. Know how a pool protects a backend, and one reported edge topic: not issuing concurrent fetches for the same resource.
4. Prepare for a discussion afterwards that follows a checklist.
5. Go is reported for one team; learn its concurrency basics if applying there.
6. Ask your recruiter whether your process uses a take-home or a review.
7. Be explicit when a defect is a design flaw versus a bug.

## What candidates report

Fastly, the edge cloud company, shows up in two kinds of source: older Glassdoor reports of take-homes, and a 2023 LeadDev article and talk by a Fastly engineering director who argues for a code review assignment instead. The talk is the most useful public detail. Confidence is low because the article does not name Fastly and the slides' details come from a search summary.

| | |
|---|---|
| Roles | Software engineers; mission control engineer (Tokyo, 2020) and customer support engineer in older reports |
| Stack | Go on the Network Control and Optimization team, per the talk summary |
| Time box | 2 days for a 2020 take-home; a code review assignment capped at 2 hours |
| Deliverable | A take-home in older reports; reviewing about 300 lines of Go with planted bugs and design flaws, followed by a 60-minute discussion |
| How it is graded | A checklist during the discussion (talk summary) |

A 2025 software engineer report (Glassdoor snippet) asks about fetching from an origin without issuing concurrent fetches for the same resource; whether this was a take-home or a live question is unclear. The LeadDev article of 18 July 2023 by Lorenzo Saino, whom Fastly's blog lists as a director of engineering, which we read, says take-homes cost candidates and interviewers time, slow hiring and cause drop-outs, and presents code review assignments as the alternative. It does not name Fastly on the page; the Fastly attribution of the process and the details above come from search summaries of the slides.

### Sources

- [Better hiring with code review assignments (LeadDev)](https://leaddev.com/hiring/better-hiring-code-review-assignments), read 2026-12-13, published 18 July 2023, author Lorenzo Saino: take-homes are time-consuming for candidates and interviewers, slow hiring and cause drop-outs; code review assignments are the alternative; the page does not name Fastly, and part of it is behind a registration prompt
- [LeadDev slides on code review assignments (PDF)](https://zephrcf.leaddev.com/wp-content/uploads/2023/07/LeadDev-better-hiring-with-code-review-assignments.pdf), read 2026-12-13 (the PDF did not load as text; details come from a search summary), talk dated October 2023 in one listing and December 2022 in another: Fastly process, about 300 lines of self-contained Go with deliberate bugs and design flaws, about 2 hours, placed after screening and before the final round; the 60-minute discussion and the checklist are from earlier search summaries and unconfirmed
- [Lorenzo Saino author page (Fastly blog)](https://www.fastly.com/blog/author/lorenzo-saino), seen via search 2026-12-13, undated: lists him as a Fastly director of engineering leading the team that builds the systems that control Fastly's network
- [Fastly interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Fastly-Interview-Questions-E814479.htm), read 2026-12-13 (search snippets only): Glassdoor interview reviews for Fastly, a Tokyo mission control engineer review from 2020 (a 2-day take-home), an undated customer support engineer review and a 2025 software engineer review; we could not confirm which review says which, so no review ID is cited

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/fastly-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

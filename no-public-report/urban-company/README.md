---
company: Urban Company
slug: urban-company
reported_format: "No take-home report found; reviewers describe machine coding rounds (a ride booking platform, a database-related task) and, in a 2026 post, an AI machine coding round"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Urban Company take-home assignment

## Practice assignment

*No public take-home has been reported for Urban Company; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/urban-company](https://thita.ai/take-home-assignments/urban-company?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a service-professional slot booking module. Professionals have weekly availability and skills; customers request a service at a time. Assign the best available professional, hold the slot, and release it if the booking is cancelled.

### Requirements

1. A booking takes the full service duration plus travel buffer; overlaps are impossible.
2. Choose among eligible professionals by rating, then by fewest bookings that day, then by id.
3. Cancellation frees the slot, and a late cancellation counts against the customer.
4. Tests and `NOTES.md` on concurrency for two customers booking at once.

### Stretch goals

- Reschedule without losing the professional if still available.
- Show the three nearest alternative slots when none is free.
- A lock-based or compare-and-set approach to concurrent bookings, with a stress test.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No double bookings |
| Design | Availability, matching and booking separate |
| Tests | Overlap boundaries, cancellations |
| Concurrency | Two bookings cannot take the same slot |

### Time box

Two hours, in the spirit of a machine coding round.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Get a working version early; machine coding rounds are time-boxed.
2. Model time as integer minutes and test boundaries.
3. Say your tie-break rule aloud.
4. Handle concurrency explicitly, even with a simple lock.
5. If an AI-assisted round is part of your loop, ask what is allowed and practise reviewing generated code critically.
6. Practise classic designs such as a vending machine or an ATM, which campus reports mention.
7. Keep code runnable at every step.

## What candidates report

We found no take-home for Urban Company engineers. Reports describe machine coding rounds. A 2026 post mentions an AI machine coding round, which we could not detail from the snippet.

| | |
|---|---|
| Roles | SDE-1, SDE-2, backend |
| Stack | Unknown |
| Time box | Unknown |
| Deliverable | Working code in machine coding rounds |
| How it is graded | Unknown |

A May 2022 SDE-2 candidate in Gurgaon was given a basic ride booking platform to build, starting with user and driver
registration. An undated Gurgaon Glassdoor review describes a first-round machine coding problem about a
database-related solution. A 2021 SDE-2 backend review mentions a HackerEarth coding test before algorithm and project
rounds. Campus reports mention design questions such as a vending machine or ATM. A 2026 SDE-2 post lists a resume and
fit round, then an AI machine coding round, which we could not detail.

Caveats: we found no take-home report at all; these are machine coding rounds, seen only as search snippets (the
LeetCode pages returned HTTP 403 when we tried to read them). Confidence is unknown.

### Sources

- [LeetCode discuss, Urban Company interview experiences (search page)](https://leetcode.com/discuss/interview-experience?query=urban%20company), seen via search, read 2026-12-13 (individual posts returned HTTP 403, so this is from search snippets): a May 2022 SDE-2 Gurgaon ride-booking machine coding round, a 2026 SDE-2 loop with an AI machine coding round (post date not confirmed) and an undated SDE-1 loop
- [Glassdoor interview reviews for Urban Company (listing)](https://www.glassdoor.com/Interview/Urban-Company-Interview-Questions-E1066580.htm), seen via search, read 2026-12-13 (undated reviews): first-round machine coding in Gurgaon, and a 2021 SDE-2 backend HackerEarth test; individual review IDs are not cited because we could not confirm which page holds which claim

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/urban-company-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

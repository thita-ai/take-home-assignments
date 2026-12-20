---
company: Lenskart
slug: lenskart
reported_format: "One 2022 off-campus report describes an assignment with a window of about four days and two coding problems, then a face-to-face round and HR; other reports describe timed online tests and technical rounds"
time_box: "About four days window (one 2022 report); 60-minute online test (a 2021 report)"
last_reviewed: 2026-12-13
---

# Lenskart take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/lenskart](https://thita.ai/take-home-assignments/lenskart?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Stores have optometrists with working hours. Customers book eye tests of a fixed length for a store and date.

### Requirements

1. `book(customer, store, date, start_minute)` assigns any free optometrist at that store, or fails with a reason.
2. A customer cannot hold two overlapping bookings across stores.
3. `slots(store, date)` returns every start time (on a fixed grid) with how many optometrists are free.
4. `cancel(booking_id)` frees the slot; cancelling twice is an error.
5. `reschedule(booking_id, new_start)` is atomic: on failure the old booking stays.
6. Tests: back-to-back bookings, a full store, a double-booked customer, a failed reschedule.

### Stretch goals

- A fair assignment rule that spreads bookings across optometrists, stated and tested.
- Waiting list that promotes the first waiting customer on cancel.
- Complexity notes for `slots` at many stores.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Overlaps handled, atomic reschedule |
| Design | Clear entities, a reusable overlap function |
| Tests | Boundaries, not just the happy path |
| Notes | Shortcuts and what you would do next |

### Time box

Two hours for the core, a day with stretch goals if you want to mimic a multi-day window, though the work is the same.

### How to submit to yourself

Run the tests, then write four lines of notes on what you chose not to build.

## How to stand out

1. Confirm the format early; reports differ from a multi-day assignment to a one-hour test.
2. For a multi-day window, finish early and polish: tests, a README and clean history.
3. Prepare graphs, trees and linked lists, which a 2024 report names for the coding test.
4. At SDE-2, prepare data structures plus CS fundamentals, then a coding and system design round.
5. Expect a techno-managerial conversation about your projects.
6. For Android roles, be ready to talk through the app you built for the assignment.
7. Treat reports from 2021 and 2022 as dated.

## What candidates report

Lenskart is the Indian eyewear retailer, online and across many stores. We found one report of an assignment with a multi-day window (February 2022) and several of timed tests. All reports are anonymous and mostly from 2021 to 2024; Naukri Code360 and LeetCode pages returned 403, so those are search snippets, not pages we read. Confidence stays low: the strongest source is a single 2022 report, more than two years old.

| | |
|---|---|
| Roles | Android developer (2022 report), SDE-2 backend (2024), campus software developers, a senior SDET (2026) |
| Stack | Not stated |
| Time box | A window of about four days with two coding problems (2022); a 60-minute online test with one problem (2021) |
| Deliverable | Two coding problems for the assignment; a single problem for the timed test |
| How it is graded | Not stated |

**What recurs.** A DSA-focused online test or assignment, then one or more technical rounds, sometimes with system design, then HR. A GeeksforGeeks SDE-2 write-up lists an HR phone screen and three technical rounds: DSA with CS fundamentals, heavy coding with system design, and a techno-managerial round.

**What is a single report.** The four-day assignment followed by a face-to-face with an Android team manager; an aptitude test then a coding test on graphs, trees and linked lists (2024); an SDE-2 backend rejection in January 2024.

**What we could not find.** Task content for the assignment, or any machine-coding round tied specifically to Lenskart. A generic AmbitionBox snippet describes machine coding for SDE-2 roles but is not about Lenskart.

### Sources

- [Naukri Code360: Lenskart off-campus, Feb 2022](https://www.naukri.com/code360/interview-experiences/lenskart/lenskart-interview-experience-off-campus-feb-2022), February 2022 per its title, read 2026-12-13 (403; search snippet only): assignment with a window of about four days and two coding problems
- [Naukri Code360: Lenskart, Mar 2021](https://www.naukri.com/code360/interview-experiences/lenskart/lenskart-interview-experience-mar-2021-exp-0-2-years-1843), March 2021 per its title, read 2026-12-13 (403; search snippet only): 60-minute online test
- [GeeksforGeeks: Lenskart interview experience for SDE-2](https://www.geeksforgeeks.org/?p=1177018), last updated 23 July 2025 (original date not shown), read 2026-12-13 (loaded): HR call of 5-10 minutes, then three technical rounds; round 1 DSA and CS fundamentals (1 hour), round 2 coding-heavy with system design, round 3 techno-managerial; no take-home
- [LeetCode Discuss: Lenskart SDE-2 Backend, Gurugram, Jan 2024](https://leetcode.com/discuss/interview-experience/4660130), January 2024 per its title, read 2026-12-13 (403; search snippet only): SDE-2 backend loop
- Glassdoor interview reviews for Lenskart, senior SDET, seen via search, May 2026 (review page not loaded): [Lenskart interview listing](https://www.glassdoor.com/Interview/Lenskart-Interview-Questions-E742328.htm), read 2026-12-13

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/lenskart-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

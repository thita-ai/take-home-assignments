---
company: MakeMyTrip
slug: makemytrip
reported_format: "No take-home report found; reviewers describe online tests, a 90-minute in-memory machine-coding round (2019 report), live coding and system design rounds"
time_box: "1.5 hours for the machine-coding round in one 2019 report; unknown otherwise"
last_reviewed: 2026-12-13
---

# MakeMyTrip take-home assignment

## Practice assignment

*No public take-home has been reported for MakeMyTrip; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/makemytrip](https://thita.ai/take-home-assignments/makemytrip?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a flight search filter and ranking module. Flights have an origin, destination, departure and arrival times, price and stops. Support filtering by price range, stops and departure window, and rank results by price, duration or a blend; connecting itineraries must have a minimum layover.

### Requirements

1. Search returns single-leg flights and one-stop connections with a minimum layover in minutes.
2. Sorting is stable and tie-breaks are documented.
3. Time zones are handled explicitly: store UTC, display local.
4. Tests and `NOTES.md` on indexing for large inventories.

### Stretch goals

- A cheapest-itinerary query across up to two stops.
- Cache popular routes with an expiry.
- A fare-class model where seats run out as bookings are made.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Layover and timezone rules hold at the boundaries |
| Design | Search, ranking and filters separate |
| Tests | Overnight flights and daylight-saving cases |
| Notes | Index choices stated |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Handle time zones deliberately; travel is full of date-line and overnight cases.
2. Prepare for a machine coding round: a clean in-memory model behind REST-style functions, in 90 minutes, and a plan for concurrent updates.
3. Practise a URL shortener design, which one report names.
4. Keep ranking rules configurable.
5. Rehearse online-test pacing for MCQs plus coding.
6. Mention caching and inventory consistency in design rounds.
7. Ask your recruiter which of the reported rounds applies.

## What candidates report

We found no report of a MakeMyTrip take-home for software engineers. Reports, mostly from 2018 to 2024, describe an online test, an in-memory machine coding round (2019), live coding and design rounds.

| | |
|---|---|
| Roles | SDE-1, SDE/SSE 2, campus hires |
| Stack | Unknown |
| Time box | 1.5 hours for the 2019 machine-coding round; online tests of MCQs plus coding in 2020 and 2022 reports |
| Deliverable | Working code in the machine coding round |
| How it is graded | Unknown |

A GeeksforGeeks post about a 2019 loop (page updated 12 July 2025) describes a machine-coding round: build a banking system
with create account, deposit or withdraw, check balance and deactivate, exposed as REST APIs, in memory with no database, in
1.5 hours, followed by a question on concurrent withdrawals and transfers. A GeeksforGeeks SDE-1 post about 2022 describes a
HackerEarth test (two coding questions plus 20 multiple-choice questions), a DSA round with two LeetCode-style problems, a
managerial and technical round and an HR call; it mentions no take-home. A 2020 online test mixed multiple-choice and
algorithmic questions (search result only), and a 2024 SDE/SSE 2 candidate was asked to design a URL shortener for booking
links (search result only).

### Sources

- [GeeksforGeeks: MakeMyTrip interview experience 2019](https://www.geeksforgeeks.org/?p=347410), read 2026-12-13, page updated 12 Jul 2025, interview 2019: 90-minute in-memory banking machine-coding round with a concurrency follow-up
- [GeeksforGeeks: MakeMyTrip interview experience for SDE-1 2022](https://www.geeksforgeeks.org/?p=879159), read 2026-12-13, interview June 2022: HackerEarth test, DSA round, managerial round, HR call
- [LeetCode discuss: MakeMyTrip SDE / SSE 2 interview experience](https://leetcode.com/discuss/interview-experience/5916765), read 2026-12-13 (page did not load; claim from a search result; 2024 per the result): URL shortener design question
- [Glassdoor interview reviews for MakeMyTrip, SDE-2 backend, seen via search, 2024](https://www.glassdoor.co.in/Interview/MakeMyTrip-Interview-Questions-E354629.htm), read 2026-12-13 (listing page; individual review not opened): backend loop

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/makemytrip-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

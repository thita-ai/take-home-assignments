---
company: Udaan
slug: udaan
reported_format: "Candidate reports (2019-2025) describe a machine coding round, either timed in a session (about 90 minutes building plus review) or sent by email as a PDF to campus candidates, then design, past-work and hiring manager rounds"
time_box: "Reported: about 90 minutes of building plus about 30 minutes of review in the live format; no multi-day take-home found for software roles"
last_reviewed: 2026-12-13
---

# Udaan take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/udaan](https://thita.ai/take-home-assignments/udaan?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an order allocation service for a B2B marketplace. Warehouses hold stock of products. A retailer places an order of several lines. The service allocates each line from warehouses by a strategy, reserves stock, and reports what was fulfilled and what is short.

### Requirements

1. Commands: `add_warehouse`, `add_stock`, `place_order`, `cancel_order`, `show_stock`, via a simple text interface or methods.
2. Allocation strategy is pluggable; implement `nearest_first` using a distance table and `fewest_shipments`, which prefers one warehouse that can fill the whole line.
3. An order is atomic by default: if any line cannot be filled, nothing is reserved. A `partial_ok` flag allows partial fills.
4. Cancelling returns stock to the exact warehouses it came from.
5. Errors (unknown product, negative quantity, duplicate order id) are explicit and never crash the program.
6. Adding a third strategy later should need no change to existing classes; say how in the README.
7. A README with how to run it and your assumptions.

### Stretch goals

- Role-based authorization: only a warehouse manager can add stock.
- Order history per retailer.
- A concurrency note on two orders racing for the last unit.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Working code | Every command runs end to end |
| Design | Strategy is an interface, not an if-chain |
| Extensibility | A new strategy and a new command fit without rewrites |
| Robustness | Bad input handled, state consistent after failures |
| Explanation | You can walk a reviewer through it in thirty minutes |

### Time box

Ninety minutes building, thirty minutes reviewing and explaining. Practise with the clock.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask in the first minutes what is in scope; reports mention a requirements phase at the start.
2. Get a working end-to-end path in the first 30 minutes and extend from there; reports say working code is the first bar.
3. Model with small classes and interfaces. Extensibility is the stated second bar.
4. Handle bad input and say so in your README.
5. Reserve the last 15 minutes for running everything and writing the README; reports mention a zipped submission with one.
6. Prepare to explain your design choices and what you would change, since a review follows.
7. Read about Udaan's business before the HR round; reports say you are asked what you know and why you want to join.

## What candidates report

Udaan's reported assignment is a machine coding round, not a multi-day project. Reports disagree on delivery: experienced-hire accounts describe a timed session, while campus accounts describe a question that arrives by email as a PDF. Most of what we found is from 2019 to 2022, with a few later reports, so confirm the current format.

| | |
|---|---|
| Roles | Software engineers, experienced hires and campus candidates |
| Stack | Choose a language; console programs or a pair of APIs are typical |
| Time box | About 90 minutes of building and about 30 minutes of review in live reports; campus reports mention an emailed PDF with unspecified timing |
| Deliverable | Working code plus a README, zipped, in one summary; explained to an interviewer afterwards |
| How it is graded | Reports say working code, class design and extensibility; no data structure puzzles |

A DesignGurus summary lists a recruiter call, the machine coding round, a design round of 45 to 60 minutes, a past-work round of 30 to 50 minutes and a hiring manager and HR round. It says no separate algorithm round is reported for experienced hires and that the machine coding round decides most outcomes. Example prompts reported include a parking lot, a deck of cards game, a carpooling service, an application with role-based authorization and a fitness booking service with two APIs. Those are reports, and prompts change. One summary says candidates are almost always asked what they know about Udaan and why they want to join.

### Sources

- [What Is the Udaan Interview Process Like?, DesignGurus](https://www.designgurus.io/answers/detail/what-is-the-udaan-interview-process-like-round-by-round), undated, read 2026-12-13: rounds, machine coding format, example problems, grading (third-party)
- [Udaan Interview Experience for Software Engineer FT (On-Campus 2022), GeeksforGeeks](https://www.geeksforgeeks.org/?p=755093), published 2022-02-01, read 2026-12-13: a machine coding round with the question emailed as a PDF (a fitness booking system with two APIs; database optional) in a campus process
- [Udaan Interview Experience for SDE-1 (2021), GeeksforGeeks](https://www.geeksforgeeks.org/?p=561821), published 2021-02-23 (page shows a July 2025 update), read 2026-12-13: first round machine coding, 90 minutes of coding plus 30 minutes of evaluation, the task being a news API client (fetch, parse and search headlines)
- [Glassdoor listing: udaan.com interview review, Glassdoor](https://www.glassdoor.com/Interview/udaan-com-Interview-Questions-E2023654.htm), review date not shown in the snippet, seen via search 2026-12-13 (snippet only; page returned 403): machine coding reports

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/udaan-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

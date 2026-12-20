---
company: Sigma Computing
slug: sigma-computing
reported_format: "A take-home coding task appears in several Glassdoor reviews (mostly undated snippets, 2021-2026): an object-oriented exercise, followed by a call about your choices and technical rounds"
time_box: "About five hours (one reviewer's estimate)"
last_reviewed: 2026-12-13
---

# Sigma Computing take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/sigma-computing](https://thita.ai/take-home-assignments/sigma-computing?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small shipping-rate calculator. A shipment has a weight, a destination zone and a service level. Prices come from rules: a base rate by weight band, surcharges (remote zone, fuel), and discounts (volume, promo code). Adding a new kind of rule must be easy, rules apply in a documented order, and two rules that make the answer ambiguous (for example two discounts both marked exclusive) must be rejected with a clear error.

### Requirements

1. A `RateCalculator` class with `add_rule(rule)` and `quote(shipment)` returning a total and a list of line items.
2. A base `Rule` class you can subclass, so a new rule kind needs no change to `RateCalculator`.
3. Rules declare a phase (base, surcharge, discount) and the calculator applies phases in a fixed, documented order.
4. Conflicting exclusive rules are rejected when added, with an error that names both rules.
5. Your own tests, including an empty shipment, a zero-weight parcel and two conflicting discounts.

### Stretch goals

- An `explain(shipment)` that prints why each line item applied.
- Rules loaded from a JSON file by name, without editing the calculator.
- Explain how you would price a million shipments a day.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Totals correct at band edges; conflicts always caught |
| Design | Rule kinds are polymorphic; the calculator does not branch on kind |
| Tests | Band boundaries, conflict and ordering tests |
| Communication | Notes explain the phase order and why it was chosen |

### Time box

Five hours, matching the one reported estimate. Stop and write the notes.

### How to submit to yourself

No starter. Create your own `tests/` with `unittest` and run `python3 -m unittest discover -s tests -v`. Then explain your class design aloud for five minutes, since reports say a walkthrough follows.

## How to stand out

1. Plan for the discussion after the take-home: be ready to defend each class boundary.
2. Use inheritance only where a new kind of rule should need no change elsewhere; say that in your notes.
3. Test the awkward cases: band boundaries, empty input and conflicting rules.
4. Do not over-engineer: a small, clear design beats a framework.
5. Document how you would extend it, since reviewers reportedly ask about adding features.
6. Keep the command-line or entry point simple and runnable in one command.

## What candidates report

This page is about Sigma Computing, the analytics company, not other firms called Sigma. Several anonymous Glassdoor reviews describe a take-home followed by a walkthrough with an engineer. We found nothing official.

| | |
|---|---|
| Roles | Software engineer, including new-grad and intern reviews |
| Stack | Python object-oriented exercises are mentioned; one reviewer mentions a file system built through a command line |
| Time box | About five hours by one candidate's estimate |
| Deliverable | A working implementation that you later discuss with an engineer |
| How it is graded | Not stated. Reviewers describe a conversation about implementation choices, and say it is not LeetCode-style |

Reports describe an OOP-style take-home, then a recruiter call, then two technical rounds. One reviewer recalls extending base classes to add a feature such as a new column. Another says a graph cycle-detection question came out of the take-home. A walkthrough of the submission with an engineer follows in some accounts. Several say it was hard to know how to prepare. Outcomes vary, with some reporting silence after submitting.

### Sources

- [Glassdoor interview listing, Sigma Computing](https://www.glassdoor.com/Interview/Sigma-Computing-Interview-Questions-E1887281.htm), reviews 2021-2026 (individual dates mostly not visible; one is November 2025), seen via search December 2026, read 2026-12-13 (snippets only, page returned 403): OOP take-home, recruiter call, two technical rounds, Python task extending base classes, file system and graph cycle detection mentions

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/sigma-computing-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

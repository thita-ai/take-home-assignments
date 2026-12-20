---
company: Zomato
slug: zomato
reported_format: "No public report of a long take-home for software roles; an AIM article reports a 7-day data-science assignment; reports describe DSA, LLD and system design rounds, with machine coding mainly for frontend roles"
time_box: "unknown; one machine coding question had a 15-minute limit"
last_reviewed: 2026-12-13
---

# Zomato take-home assignment

## Practice assignment

*No public take-home has been reported for Zomato; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/zomato](https://thita.ai/take-home-assignments/zomato?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Model the core of an order-tracking service for a food delivery app and write it as clean, tested code. Orders move through states: placed, accepted, preparing, picked up, delivered, cancelled. Subscribers want to be notified of changes. Use any language, in about three hours.

### Requirements

1. An `Order` has a state machine with legal transitions only; illegal ones raise a specific error.
2. Support `subscribe(order_id, callback)` with callbacks invoked in subscription order on every transition. A failing callback must not stop others or roll back the transition.
3. Cancellation is allowed until pickup and records a reason.
4. `history(order_id)` returns the transitions with an injected clock's timestamps.
5. A README with a state diagram in text, your assumptions, and what you would change for many orders arriving concurrently.

### Stretch goals

- Add an ETA estimator that can be swapped for another strategy.
- Add a rule that an order not accepted within a timeout is cancelled automatically, using an injected clock.
- Persist history through an interface and show an in-memory and a file implementation.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | State machine is complete and illegal moves rejected |
| Design | Observer and state logic cleanly separated |
| Tests | Transitions table, failing callbacks, cancellation boundary |
| Communication | Diagram and assumptions that match the code |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- every pair of states is checked against a table of legal moves;
- a callback that raises does not block the next callback or the transition;
- cancel after pickup is refused;
- history timestamps come from the injected clock and are in order.

## How to stand out

1. Ask which round format you have. Reports show backend loops with DSA, design and culture rounds, and machine coding mostly for UI and mobile.
2. For low-level design, draw the entities and state transitions before code; reports mention designs such as a food order tracker and a notification system.
3. Practise explaining while you type. A reported machine coding question had a 15-minute limit with screen sharing.
4. For UI roles, brush up on the JavaScript event loop and React reconciliation, which one report lists.
5. Be ready for a cache design such as LFU in pseudocode; one 2026 report mentions it.
6. Prepare for the culture and VP conversations: why this company, what you want to own.
7. Write clean small functions; in a short round readability is what the reviewer sees.

## What candidates report

We found no public report of a take-home assignment for software roles at Zomato (now part of Eternal) as of Dec 2026. Data-science roles are different: an Analytics India Magazine article reports a hands-on coding assignment with seven days to complete it (see Sources). Reports describe DSA, low-level design and culture rounds, and occasional machine coding for UI and mobile roles. The practice assignment is generic.

| | |
|---|---|
| Roles | SDE-1 backend, SDE-1 UI, iOS and SDE intern reports |
| Stack | React and JavaScript for UI loops; not specified for backend |
| Time box | 15 minutes for one reported machine coding question; others unspecified |
| Deliverable | Live code on a shared screen |
| How it is graded | Unknown |

**What is reported.** An iOS SDE-1 candidate was asked a machine coding question while sharing their screen with a 15-minute limit. A June 2025 SDE-1 UI candidate describes a first round of UI and machine coding including the event loop and React reconciliation. Backend reports describe two technical rounds plus a managerial round, DSA and system design in the first, and an LFU cache design by pseudocode in 2026. Final conversations with a VP are described as about fit and motivation.

**What is not reported.** A take-home for software roles. For data science, an Analytics India Magazine article reports a fourth-round coding assignment with a problem statement and data to solve within seven days, assessed on exploratory data analysis and code structure; its page showed a last-updated date of 24 December 2024 and it is third-party, not Zomato.

### Sources

- [Data science hiring process at Zomato (Analytics India Magazine)](https://analyticsindiamag.com/data-science-hiring-process-at-zomato/), seen via search result 2026-12-13 (last updated 2024-12-24 per the result): seven-day data-science coding assignment; third-party, data-science roles only
- [LeetCode Discuss posts for Zomato](https://leetcode.com/discuss/interview-experience?query=Zomato), seen via search snippets 2026-12-13; the search page is linked, not the individual posts, and none was re-opened. Posts reported: (1) Zomato SDE-1 UI interview experience (undated): UI and machine coding round; (2) SDE-1 interview experience at Zomato (undated): round structure; (3) Zomato (Eternal) SDE Gurugram Aug 2025 (2025): three rounds and the final conversation

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/zomato-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Prefect
slug: prefect
reported_format: "Unconfirmed: Glassdoor reviews (none openable by us) from 2021 to 2023 describe a take-home advertised as 2-3 hours (one reviewer says it took nearly 5), followed by a code-along interview based on that take-home, within a process of several interviews; a 2023 senior review mentions designing a REST API for a cache"
time_box: "Advertised as 2-3 hours (2022 review)"
last_reviewed: 2026-12-13
---

# Prefect take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/prefect](https://thita.ai/take-home-assignments/prefect?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a small library to run a flow, a set of Python functions (tasks) with dependencies, recording the state of each task run.

### Requirements

1. A `task` decorator registers a function with optional `retries` and `retry_delay` (seconds, injected clock).
2. A `Flow` runs tasks in dependency order and returns a mapping from task name to result.
3. Task states are Pending, Running, Completed, Failed and Retrying; a run records every state change with a timestamp.
4. A failed task retries up to its limit; downstream tasks of a task that ultimately fails are marked NotRun, and the flow result says so.
5. Detect a dependency cycle before running anything.
6. Tests: diamond graph, a flaky task that passes on the third attempt, a failing task with downstream tasks, a cycle.

### Stretch goals

- Cache keys: skip a task whose inputs have not changed since a previous completed run.
- Run independent tasks concurrently with a thread pool, keeping state records deterministic.
- A renderer that prints the run as a timeline.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Design | Small API, state machine explicit, no global mutable state |
| Correctness | Order, retries, NotRun propagation |
| Tests | Deterministic with a fake clock |
| Communication | README with design choices and trade-offs |

### Time box

Three hours, to match the advertised range; keep to it.

### How to submit to yourself

Be ready to extend it in a live session: ask a friend to request a new feature, such as caching, and add it in half an hour.

## How to stand out

1. Keep to the advertised 2-3 hours even if the task is open-ended, and say what you left out. One reviewer found it ran to nearly five hours.
2. Expect a live session built on your own submission; be able to change it quickly.
3. Write a README on trade-offs; Prefect-style developer tools reward API clarity.
4. Prepare a REST API design exercise (for example, a cache with endpoints), as one senior review mentions.
5. Be ready for a long process of several interviews, with culture and motivation questions.
6. Know Python well and, if you can, have used Prefect's open source before.
7. Ask the recruiter how many hours the take-home is meant to take and what it will be judged on.

## What candidates report

Prefect Technologies builds Prefect, the open-source Python workflow orchestration framework and its cloud platform. We found a handful of anonymous Glassdoor reviews about a take-home. One caveat: the review snippets do not show the company's product, so we could not confirm independently that every review is about this Prefect and not another company with the same name. Read them as unconfirmed.

| | |
|---|---|
| Roles | Software engineer, senior software engineer |
| Stack | Not stated |
| Time box | Advertised as 2-3 hours; one reviewer says nearly 5 |
| Deliverable | A take-home, then a live code-along based on it |
| How it is graded | Not stated; Prefect's public reply on one review describes a structured process |

**What recurs.** A take-home followed by a live technical session built on it, inside a process of several interviews (one reviewer counted seven, over about three months, via a recruiter).

**What is a single report.** The complaint that the time estimate was too low, to which Prefect replied that it would make estimates more accurate; a 2023 senior prompt about designing a REST API with endpoints that give the behaviour of a cache; a review saying the process focused more on culture and passion than technical depth.

**What we could not find.** The take-home content, anything newer than 2023, or any official page describing the process.

### Sources

- [Glassdoor interview reviews for Prefect](https://www.glassdoor.com/Interview/Prefect-Interview-E5620113.htm), software engineer, seen via search, read 2026-12-13 (review dates 2021 to 2023 as shown in search results; pages returned 403 so none opened, review-specific IDs dropped): take-home advertised as 2 to 3 hours, code-along, about seven interviews over three months via a recruiter, Prefect's public replies
- [Talk Python episode 365: Solving Negative Engineering Problems with Prefect](https://talkpython.fm/365), published 12 May 2022, read 2026-12-13 (page opened): background only, with Prefect's CTO describing the company as a workflow orchestration company; it says nothing about hiring

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/prefect-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

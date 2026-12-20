---
company: Two Sigma
slug: two-sigma
reported_format: "Official page describes live interviews only; timed online assessments reported (HackerRank two questions); one unconfirmed Glassdoor report of a roughly 3-hour quantitative coding challenge; no multi-day take-home"
time_box: "about 75 minutes (HackerRank) to about 3 hours (one quantitative role)"
last_reviewed: 2026-12-13
---

# Two Sigma take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/two-sigma](https://thita.ai/take-home-assignments/two-sigma?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A lab has numbered machines 0, 1, 2, ... and a list of jobs `(start, end)` arriving sorted by start. Implement `assign_machines(jobs)` that gives each job the lowest-numbered machine that is free at its start time (a machine is free at the instant a job on it ends), opening a new machine only when none is free, and returns the assignment plus the peak number of machines used. Then implement `rolling_stats(prices, window)` that returns, for each position, the rolling mean and the rolling maximum, in linear time.

### Requirements

1. `assign_machines` uses two heaps (free machines by number, busy machines by end time) and handles an empty job list and many jobs ending at the same instant.
2. The rolling maximum uses a monotonic deque, not a rescan of the window.
3. Tests with a naive implementation as the reference on random data.
4. `NOTES.md`: complexity of each function and what changes if jobs are not sorted by start time.

### Stretch goals

- A time-weighted average where samples are irregularly spaced.
- Handle missing values (None) with a documented policy.
- Allow a job to be rejected if it waits more than a given time for a machine, and report the rejected count.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Matches the naive reference on thousands of random cases |
| Efficiency | Streaming and linear-time as stated |
| Rigor | Edge cases and numerical behaviour considered |
| Communication | Complexity and assumptions documented |

### Time box

Three hours. That matches the single unconfirmed 3-hour report, not a published rule; for the 75-minute HackerRank version, do only `rolling_stats` and half of `assign_machines`.

### How to submit to yourself

Run the random comparison with at least a few thousand cases and commit the seed so it is reproducible.

## How to stand out

1. Compare every fast routine against a simple one on random inputs.
2. State numerical assumptions: floating point accumulations drift.
3. Prepare for log-merging and feed-combining questions like the Aced report describes; this practice task trains the same heap habits on a different problem.
4. Read the official interviewing page for your role.
5. Practise Python data structures: heapq, deque, bisect.
6. For quantitative roles, brush up on probability and data analysis.
7. Pace a two-question timed test with a clear split.

## What candidates report

For standard software engineering roles, we found timed online assessments and no multi-day take-home. One report, for a quantitative software engineering role, describes a coding challenge of about three hours with two questions. Confidence is low: most reports are Glassdoor snippets, and Two Sigma's own page describes live codepair interviews and no take-home.

| | |
|---|---|
| Roles | Software engineer; quantitative software engineer (the three-hour report) |
| Stack | Several languages allowed in the three-hour report; Python tasks mentioned |
| Time box | About 75 minutes for a two-question HackerRank in one report; about 3 hours in the quantitative report |
| Deliverable | Working solutions; function implementation and data analysis in the longer report |
| How it is graded | Unknown |

The Aced write-up we read (undated, about April 2026), for a senior engineer, lists a recruiter screen, an online assessment with LeetCode-style problems and short multiple-choice questions, and a final round: a coding task on parsing and merging log streams, a system design task that combines several sources into a feed, and behavioural questions. Other snippets mention Python tasks building a mock database class, state machines, graphs and dynamic programming. Glassdoor's average for the process length is about 26 days. Two Sigma's official page on interviewing for software engineering, which we read, describes three 60-minute technical interviews in a shared codepair and forbids AI tools; it does not describe a take-home.

### Sources

- [Interviewing for software engineering (Two Sigma)](https://www.twosigma.com/careers/interviewing-at-two-sigma/interviewing-for-software-engineering/), read 2026-12-13, undated page (2026 footer): up to 3 rounds; three 60-minute technical interviews in a shared codepair in C, C++, Java or Python, possibly with a system design exercise; later interviews about 60 minutes on past projects; no take-home or separate online coding challenge is described; ChatGPT and other AI tools are prohibited
- [Two Sigma senior software engineer interview (Aced)](https://www.aced.io/experiences/two-sigma-senior-software-engineer-interview-46a3f5), read 2026-12-13, undated (the page says the interview was about 8 months before our read, so roughly April 2026): recruiter screen, online assessment with LeetCode-style problems and short multiple-choice questions, a final round with a log-stream parsing and merging task, a feed-merging system design task and behavioural questions; about 2 weeks end to end
- [Two Sigma interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Two-Sigma-Interview-Questions-E241045.htm), read 2026-12-13 (search snippets only, undated): Glassdoor interview reviews for Two Sigma, software engineer, mention a two-question HackerRank of about 75 minutes and, in a single quantitative software engineering review, a challenge of about 3 hours; we could not confirm which review says which, so no review ID is cited

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/two-sigma-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

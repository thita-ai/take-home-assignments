---
company: Citrix
slug: citrix
reported_format: "No take-home found; reports describe timed online tests (mostly India campus hiring, around 2018-2021, July 2020 for the one dated source) and live interviews"
time_box: "online test 2 hours (campus reports); live stages 45 to 60 minutes"
last_reviewed: 2026-12-13
---

# Citrix take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/citrix](https://thita.ai/take-home-assignments/citrix?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Implement a `Scheduler` with `add(task_id, priority, delay, depends_on)`, `next_ready(now)` and `complete(task_id, now)`. A task is ready when its start time has arrived (`now >= added_at + delay`) and everything it depends on has completed; `next_ready` returns the highest-priority ready task, breaking ties by insertion order. Reject dependency cycles at `add` time.

### Requirements

1. Time is an argument, never read from the clock.
2. `next_ready` does not rescan every task each call; explain the structure you used.
3. Cycles and unknown dependencies are rejected with clear errors.
4. A test script with a fixed seed that builds a random task graph and checks the order against a naive version.
5. `NOTES.md`: how the design changes when the scheduler runs on several servers.

### Stretch goals

- Retries: a failed task is re-queued with exponential backoff and a maximum attempt count.
- Memory is bounded: completed tasks are evicted after a retention period.
- Fairness: one submitter with thousands of tasks must not starve a submitter with one.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Readiness, priority and tie-breaking behave per the definition |
| Efficiency | `next_ready` avoids rescanning every task, with the reason explained |
| Design | Cycle detection and errors are clean and testable |
| Communication | Distributed concerns discussed honestly |

### Time box

Three hours for the build, plus 30 minutes for notes. No source gives a take-home time box; this is practice pacing.

### How to submit to yourself

Run the random-graph script and confirm your scheduler and the naive version agree on every graph; explain any difference you find.

## How to stand out

1. Be able to explain at least two ways to pick the next task from a queue and their trade-offs.
2. Practise the URL shortener and rate limiter designs the scaleengineer page mentions (they are examples from an undated page).
3. Prepare 60-minute design walk-throughs with estimates.
4. Practise the HackerRank format: multiple choice and two coding problems in two hours.
5. Do not assume campus-era reports describe today's process.
6. Ask the recruiter about the stages and the test platform.
7. Prepare behavioural examples for the hiring manager round.

## What candidates report

We found no public report of a take-home at Citrix. Reports describe timed online tests, mostly from India campus hiring between 2018 and 2021, and live interviews. Citrix is now part of Cloud Software Group, and these reports may not reflect the current process. Confidence is low.

| | |
|---|---|
| Roles | Software engineer, SDE, campus hiring |
| Stack | Not stated |
| Time box | 2-hour online test (campus reports); live stages of 45 to 60 minutes |
| Deliverable | 40 multiple-choice questions plus 2 coding questions in the campus test; live coding and design afterwards |
| How it is graded | Unknown |

An undated scaleengineer page we read lists four stages for a software engineer I role: an HR screen of about 45 minutes, a data-structures-and-algorithms interview of about 60 minutes, a system design interview of about 60 minutes (a URL shortener or a rate limiter are given as examples) and a hiring manager interview of about 45 minutes. It mentions no take-home. Campus reports on GeeksforGeeks and Naukri Code360 describe a HackerRank test with multiple-choice and two coding questions in two hours.

### Sources

- [Citrix software engineer I process (scaleengineer)](https://scaleengineer.com/interviews/citrix/software-engineer-i-software-engineer), read 2026-12-13, undated page: four stages (HR screen 45 min, DSA 60 min on a shared online editor, system design 60 min, hiring manager 45 min), about 14 days; no take-home mentioned
- [Citrix interview experience, SDE (GeeksforGeeks)](https://www.geeksforgeeks.org/?p=336289), read 2026-12-13 (search snippet only), undated: online test and live coding
- [Citrix campus interview experience, July 2020 (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/citrix/citrix-interview-experience-on-campus-jul-2020-1938), read 2026-12-13 (search snippet only; page returned 403 when fetched), July 2020 per its title: 2-hour HackerRank test
- [Citrix software engineer interview guide (Interview Query)](https://www.interviewquery.com/interview-guides/citrix-software-engineer), read 2026-12-13 (search snippet only), undated: generic guide, no take-home seen

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/citrix-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

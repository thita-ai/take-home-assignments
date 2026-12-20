---
company: AMD
slug: amd
reported_format: "No take-home found. Candidates report an online assessment (multiple choice on OS and C++ plus coding), a debug-existing-code exercise, and live data-structure questions"
time_box: "Unknown"
last_reviewed: 2026-12-13
---

# AMD take-home assignment

## Practice assignment

*No public take-home has been reported for AMD; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/amd](https://thita.ai/take-home-assignments/amd?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

You are given a list of compute jobs. Each job has an id, a duration in ticks and a list of job ids it depends on. There are N identical compute units. Write a scheduler that decides which job runs on which unit and when, and reports the total time to finish everything (the makespan).

### Requirements

1. Validate the input: unknown dependency ids and cycles raise a typed error that names the offending job.
2. Run a simulation in integer ticks. A job may start only when every dependency has finished and a unit is free.
3. When several jobs are ready, pick by longest remaining critical path first, ties by id. Document the rule.
4. Return a schedule: for each job its unit, start tick and end tick, plus the makespan.
5. A `utilisation()` helper: busy ticks divided by units times makespan, as a fraction.
6. Tests with one unit, many units, a chain, a diamond and a cycle.

### Stretch goals

- A second program, `buggy_schedule.py`, that you write with three planted defects, then a test file that finds each one. Debugging is reported in AMD loops, so practise reading code you did not write.
- Run the same jobs with a real thread pool and compare the order to your simulation.
- Add a per-job memory need and a per-unit memory limit.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Dependencies always respected; makespan matches hand calculation |
| Algorithm | Critical-path priority computed once, with cycle detection |
| Errors | Cycles and bad ids fail loudly and specifically |
| Tests | Chain, diamond, single unit, ties, cycle |
| Notes | Explains why the priority rule is not always optimal |

### Time box

Three hours.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Treat "no take-home found" as a reason to ask the recruiter what the first screen is.
2. Refresh C++ object-oriented basics and operating-system concepts such as processes, threads and scheduling, since an assessment reports multiple choice on them.
3. Practise reading unfamiliar code: write a failing test first, then fix, then explain the cause in a sentence.
4. Be able to explain parallelism in plain terms: what can run together, what must wait, what shared state needs protecting.
5. Prepare to discuss your own projects in depth; a reviewer says the interviewer asked about them.
6. Know a dynamic programming pattern and a range-query structure cold.

## What candidates report

We found no public report of a take-home project at AMD. What candidates do describe is an online assessment, a debugging round and live coding, and this page says so plainly rather than guess. The practice task is original, built around work that suits a chip company's software teams: scheduling dependent jobs across compute units.

| | |
|---|---|
| Roles | Software engineering roles at several offices (Glassdoor) |
| Stack | C++ and operating-system topics appear in an online assessment; otherwise not stated |
| Time box | Unknown |
| Deliverable | Solved coding questions; in one report, a fixed program |
| How it is graded | Unknown |

One reviewer who cleared an online assessment describes multiple-choice questions on operating systems and C++ object-oriented concepts plus two coding problems, one on dynamic programming and one on a segment tree. Another describes being asked to debug a given program and later to optimise a task for parallel execution. A third calls a debugging-and-explain round the hardest of four. Others mention linked lists, project discussion and some operating-system questions. These are anonymous, from different years and offices. No take-home project appeared in what we read.

### Sources

Note: Glassdoor returned HTTP 403, so Glassdoor claims come from search snippets we could not open in full. We do not link individual reviews because we could not confirm which one holds which claim; Glassdoor is cited as interview listings, seen via search in December 2026. Review dates are given where a snippet showed one and are otherwise undated.

- [Glassdoor interview listing for AMD, Glassdoor](https://www.glassdoor.com/Interview/AMD-Interview-Questions-E15.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): multiple choice on OS and C++, plus a dynamic programming and a segment tree problem (online assessment with MCQ and coding); a coding assessment that asked the candidate to debug code (debug the given code); a task to be optimised in parallel (optimise for parallel execution)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/amd-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

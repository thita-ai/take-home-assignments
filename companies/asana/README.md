---
company: Asana
slug: asana
reported_format: "Varies by year and role: a 60-minute take-home within a two-week window graded on readability and design, a one-hour challenge graded on correctness, design and readability, a CodeSignal test with four problems, a UI take-home (2018) and a product-oriented assignment (2022)"
time_box: "60 minutes of work, within a two-week window, in one report; a strictly timed one hour in another"
last_reviewed: 2026-12-13
---

# Asana take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/asana](https://thita.ai/take-home-assignments/asana?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Model a project of tasks. Each task has an id, a title, an estimate in whole days, an optional parent task (for subtasks) and a list of tasks it depends on. Provide queries over the project.

### Requirements

1. Reject a dependency that would create a cycle, naming the cycle in the error.
2. `ready(project, done)` returns tasks not in `done` whose dependencies are all in `done`, sorted by id.
3. `finish_day(project)` returns the earliest finishing day of the whole project, assuming unlimited people and that a task starts the day after its last dependency ends.
4. A parent task is complete only when all subtasks are; a parent's own estimate is ignored if it has subtasks.
5. Tests for a diamond dependency, a cycle, a task with subtasks, and an empty project.

### Stretch goals

- Return the critical path (the chain of tasks that sets the finish day).
- Add a limit of N people working at once and recompute the finish day with a simple greedy rule.
- Print the project as an indented tree.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Design | Clear types; queries do not mutate; small functions |
| Readability | Names that explain the rules |
| Correctness | Topological order, cycles, subtasks right |
| Tests | Written and run; edge cases included |
| Completeness | What you finished is finished; what you left out is stated |

### Time box

One hour for the core, up to two with stretch goals and a README. Stop and write down what you did not do.

### How to submit to yourself

Run your tests before you submit, and then run them once more on a clean checkout.

## How to stand out

1. Where the reports stress design and readability, spend your time there: small functions, honest names, no clever tricks.
2. Write tests and run them. One reviewer reports a negative reaction when tests were missing and the task unfinished.
3. If it is a one-hour limit, deliver a finished smaller scope rather than an unfinished larger one.
4. For a UI-flavoured task, show a working end-to-end behaviour before polishing styles.
5. For a product-flavoured task, state the user problem, your assumptions and the trade-offs you made.
6. If you get a CodeSignal test instead, triage: the reports suggest solving some problems fully matters more than touching all four.
7. Prepare for a conversation about collaboration and mentorship, which a recent report mentions.

## What candidates report

Asana is the work-management software company. Anonymous reviews describe several short assignments, mostly around an hour, with a grading emphasis on design and readability. Reports span 2017 to 2026 and the process has probably changed. Asana's own 2016 engineering interview guide (read 2026-12-13) describes a collaborative interview style but does not describe any take-home, so everything below rests on anonymous reviews we could see only as search snippets (the review pages returned 403 to our fetch).

| | |
|---|---|
| Roles | Software engineer (several years), a UI-focused role (2018), a product-oriented role (2022) |
| Stack | Not stated |
| Time box | 60 minutes, to be completed within two weeks (one report, June 2026); a one-hour challenge with strict timing (another, undated) |
| Deliverable | A coding task; a UI take-home after a recruiter call (2018); a product-oriented assignment (2022) |
| How it is graded | Readability and design weighed more than correctness or optimisation (one report); correctness, design and readability (another) |

**What recurs.** An hour-long coding task, graded in part on design and readability, and a CodeSignal test with four problems for some candidates. One reviewer says solving one or two problems usually advances candidates and that solving three felt promising.

**What is a single report.** The reviewer who was told the work was unfinished and the tests had not been written or run; the 2018 UI take-home; the 2022 product assignment, described as needing product management experience to do well. Recent 2026 reports mention medium LeetCode-style problems, system design and a live round about mentorship.

**What we could not find.** The task content. Jointaro also lists a pass rate for US software engineers, which we do not repeat since it is a self-reported figure.

### Sources

- [Glassdoor interview listing for Asana, Glassdoor](https://www.glassdoor.com/Interview/Asana-Interview-Questions-E567443.htm), seen via search 2026-12-13 (review pages did not load, so claims come from snippets): a review dated June 2026 describes a 60-minute take-home to finish within two weeks, graded on readability and design over correctness or optimisation; another, undated, describes a strictly timed one-hour challenge graded on correctness, design and readability; an undated snippet mentions a CodeSignal test with four problems; an August 2020 apprentice report is also in the listing
- [Jointaro: Asana software engineer, US, September 2018](https://www.jointaro.com/interviews/companies/asana/experiences/software-engineer-united-states-september-1-2018-no-offer-negative-ad94a81f/), dated September 2018, read 2026-12-13 (search snippet only): 2018 experience, no offer
- [Asana: the engineering interview guide (Inside Asana)](https://asana.com/inside-asana/asana-engineering-interview-guide), published 24 March 2016, read 2026-12-13: loaded; collaborative problem solving, no take-home or time limit stated

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/asana-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

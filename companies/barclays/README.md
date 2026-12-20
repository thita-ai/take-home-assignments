---
company: Barclays
slug: barclays
reported_format: "No take-home found. Reports describe a timed online coding test (Codility or HackerEarth) followed by live technical interviews"
time_box: "A 2-hour window with a 45-minute test in one campus report (October 2022); a third-party guide says 60-90 minutes (July 2026)"
last_reviewed: 2026-12-13
---

# Barclays take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/barclays](https://thita.ai/take-home-assignments/barclays?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Work in one sitting, under a timer. All three tasks use invented data.

1. **Statement reconciliation.** You have two lists of transactions, `bank` and `ledger`, each with `(id, amount_pence, date)`. Return the ids that appear in only one list, and the ids whose amounts differ.
2. **Overdraft windows.** Given a chronological list of balance changes for one account, return the longest stretch of consecutive entries during which the running balance stayed below zero (start index and length).
3. **SQL.** Given `accounts(id, owner_id, opened_on)` and `transfers(id, from_account, to_account, amount_pence, made_on)`, write a query returning, for each owner, the total amount sent in the most recent calendar month that has any transfers.

### Requirements

1. Write Python 3 for tasks 1 and 2 and standard SQL for task 3.
2. Each Python task needs at least three tests, including an empty input.
3. State the time and space cost of each solution in a comment.
4. Do not look anything up during the timer.

### Stretch goals

- Solve task 2 in a single pass.
- Handle duplicate ids in task 1 as a multiset and explain your choice.
- Rewrite the SQL to be correct when two transfers share a timestamp.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | All tests pass, empty and single-element inputs included |
| Efficiency | Hashing for task 1, a single scan for task 2 |
| Money handling | Integers for pence, no floats |
| SQL | Grouping and the month filter are right |
| Communication | Complexity noted in comments |

### Time box

Ninety minutes, since the one report mentions a two-hour window with 45 minutes of coding; this set is deliberately a bit longer so you have room for tests.

### How to submit to yourself

Start a timer, work until it rings, then run the tests you wrote and note which tasks were incomplete.

## How to stand out

1. Read every question before starting and solve the easiest first; test cases are usually scored per problem.
2. Use integers for money, and say so.
3. Test empty and single-item inputs before you submit.
4. Know your language's standard library well enough not to look things up; reports describe SQL and OOP multiple-choice questions too.
5. For the live round, rehearse explaining your CV projects out loud, since reports say technical questions follow them.
6. If your route is the UK graduate programme, practise the group exercise and case study format as well, not only code.
7. Ask your recruiter which platform and duration apply to your role; reports vary.

## What candidates report

We found no public report of a true take-home assignment at Barclays as of December 2026. What candidates describe instead is a timed online
assessment, then live interviews. This page treats the timed test as the closest equivalent, says so plainly, and gives a clearly labelled practice
set for it. The practice set is not a take-home and not Barclays material.

| | |
|---|---|
| Roles | Software engineer, graduate software engineer, software developer, internship |
| Stack | Any common language on the platform; reports also mention questions on databases, SQL and object-oriented programming |
| Time box | One report gives a 2-hour window with about 45 minutes for the coding part; others do not say |
| Deliverable | Solutions to a handful of coding problems on an online platform, sometimes with multiple-choice questions |
| How it is graded | Unknown. Reports describe test cases passing |

**What recurs.** A coding test on Codility (one guide says the bank has standardised on it) or HackerEarth, with a few easy-to-medium problems, then a technical screen
with one or two coding questions and questions about your CV and projects, then an HR round. Some experienced-hire reports skip straight to the coding test.
A UK graduate route is described as an assessment centre with a group exercise and a case study.

**What is a single report.** Harder draws with graphs and dynamic programming come from individual accounts. The HackerEarth window is one GeeksforGeeks account of an October 2022 campus process (30 multiple-choice plus 2 coding questions), so it is old and may not apply to your route. Both guides cited
are third-party sites, not Barclays.

### Sources

- [Barclays Interview Guide (2026): Software and Strats Tech Roles, techinterview.org](https://www.techinterview.org/companies/barclays/), published 3 July 2026, updated 12 July 2026, read 2026-12-13 (page loaded): experienced hires usually take a Codility test, a timed set of two or three problems in the browser; the online-assessment stage is put at 60-90 minutes (third-party guide, not Barclays)
- [Barclays Interview Experience for Software Engineer, GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/barclays-interview-experience-for-software-engineer/), page last updated 13 June 2023, interview in October 2022 (campus hiring), read 2026-12-13 (page loaded): HackerEarth, a two-hour window with 45 minutes for the test, 30 multiple-choice questions plus 2 coding questions
- Interview Query, Barclays Software Engineer Interview Guide, undated ([link](https://www.interviewquery.com/guides/barclays-software-engineer)), seen via search 2026-12-13; the page returned an error when we tried to read it, so the stages are unconfirmed
- [Glassdoor interview listing for Barclays, Glassdoor](https://www.glassdoor.com/Interview/Barclays-Graduate-Software-Engineer-Interview-Questions-EI_IE3456.0,8_KO9,35.htm), seen via search 2026-12-13 (listing pages not loaded, review dates unconfirmed): a UK graduate process; an Australian software developer review describes an online coding test, technical rounds and an HR round

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/barclays-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

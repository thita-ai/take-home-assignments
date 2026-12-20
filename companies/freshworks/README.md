---
company: Freshworks
slug: freshworks
reported_format: "Freshworks Inc.: a small JSON create-read-delete assignment (one backend report, about Aug 2019), an emailed online test for frontend (2024) and data-structure rounds (2025). A roughly one-week take-home app plus walkthrough is reported only for FreshWorks Studio, a different company"
time_box: "Not stated for Freshworks Inc. (the one-week figure is from one January 2022 FreshWorks Studio review, a different company)"
last_reviewed: 2026-12-13
---

# Freshworks take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/freshworks](https://thita.ai/take-home-assignments/freshworks?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the core of a helpdesk: tickets with a priority, a status and a service-level deadline. Tickets are stored as an append-only JSONL event log, and current state is rebuilt by replaying it. A function reports which tickets are about to breach their deadline, and a business-hours calendar controls how deadlines are computed.

### Requirements

1. Record ticket creation, updates and deletion as events appended to a JSONL log, with ids; current state is rebuilt by replaying the log. A torn final line must be tolerated.
2. Priority sets the response target in business hours: urgent 1, high 4, normal 8, low 24. Business hours are Monday to Friday, 09:00 to 17:00, in one fixed time zone.
3. `due_at(created_at, priority)` returns the deadline, skipping nights and weekends.
4. Status moves only along allowed transitions (open, pending, resolved, closed); an illegal move raises a typed error.
5. `at_risk(now, within_minutes)` lists open tickets whose deadline falls inside the window, most urgent first.
6. Tests for deadlines that cross a weekend, a ticket created at 16:59 on a Friday and a corrupted log line (error names the line).

### Stretch goals

- Pausing the clock while a ticket is pending on the customer.
- A simple full-text search over subject and body.
- An audit log of every change, stored in the same file format.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Business-hours arithmetic is right at every boundary |
| Persistence | Replayable log; a torn or bad line gives a clear error, not a crash |
| State | Transitions are explicit and tested |
| Tests | Weekend, end of day, pending pause, corrupt file |
| Notes | Says how this changes with a database and many writers |

### Time box

Three hours. If a real take-home gives you a week, still plan to spend a focused day and document the rest.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Check which company a report is about before you use it; the Studio and Freshworks Inc. are different employers.
2. Ask your recruiter which format applies: take-home, online assessment or live data-structure rounds all appear in reports.
3. If a take-home ends in a walkthrough, prepare to explain trade-offs; write them in your README as you go.
4. For a small JSON-style assignment, show care in the unglamorous parts: validation, durable writes, clear errors.
5. If deployment is asked for, give a one-command way to run the app and say what you would harden.
6. For the data-structure screen, practise the Blind 75 list under a timer, as a LeetCode post listed as 2025 suggests.

## What candidates report

Reports of a Freshworks take-home exist but are thin, mostly old and partly about a differently named company (see below). This page separates the claims, says which are about which unit, and gives an original practice task shaped like a customer-support product.

Name caution: "FreshWorks Studio" in Vancouver is a software consultancy and not the same company as Freshworks Inc., the maker of Freshdesk and Freshservice. Two of the reports below are for the Studio and are included only because search results mix them. We have labelled them.

| | |
|---|---|
| Roles | Senior engineering at FreshWorks Studio (two reports); backend, frontend and senior software engineer at Freshworks Inc. (others) |
| Stack | Not stated for the Studio take-home; JavaScript, CSS and React in a 2024 online assessment |
| Time box | Unknown for Freshworks Inc.; about one week in one Jan 2022 review of FreshWorks Studio (a different company) |
| Deliverable | An app built and deployed, then walked through with engineers (Studio); a JSON create, read and delete program (one backend report, about Aug 2019) |
| How it is graded | Unknown; the Studio walkthrough covers design trade-offs |

For the Studio, one January 2022 reviewer describes an app development and deployment take-home with about a week to finish, and a later Studio report (undated in the snippet) describes a take-home followed by a walkthrough with a couple of engineers and a technical deep dive. For Freshworks Inc., a backend candidate describes (the review appears to date from about August 2019, not 2022) an assignment about create, read and delete operations using JSON and a negative outcome. A 2024 frontend candidate describes an emailed online assessment with multiple-choice JavaScript and CSS plus a React coding section, and a senior candidate (LeetCode Discuss, listed as 2025) describes two data-structure problems in a first round, with advice to be comfortable with the Blind 75 list. We read search snippets only: Glassdoor and LeetCode returned HTTP 403.

### Sources

Note: we could not open individual reviews, so Glassdoor is cited as listing pages, seen via search in December 2026, with no review-specific link.

- [Glassdoor interview listing, FreshWorks Studio](https://www.glassdoor.com/Interview/FreshWorks-Studio-Interview-Questions-E1289215.htm), review dated Jan 2022, seen via search 2026-12-13 (snippet only, page returned 403): about a week to build and deploy an app. This is the Studio, not Freshworks Inc.
- [Glassdoor interview listing, Freshworks](https://www.glassdoor.co.in/Interview/Freshworks-Interview-Questions-E1680273.htm), backend review about Aug 2019, seen via search 2026-12-13 (snippet only, 403): JSON create, read and delete assignment
- [Freshworks Interview Experience, LeetCode Discuss](https://leetcode.com/discuss/post/6695262/freshworks-interview-experience-by-anony-l2v2/), listed as 2025, seen via search 2026-12-13 (snippet only, 403): recent data-structure screening reports
- [Freshworks interview experience, Naukri Code360](https://www.naukri.com/code360/interview-experiences/freshworks/freshworks-interview-experience-nov-2019-exp-0-2-years), Nov 2019 per its URL, seen via search 2026-12-13 (snippet only): older candidate account listed in search results

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/freshworks-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

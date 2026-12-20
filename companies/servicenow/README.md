---
company: ServiceNow
slug: servicenow
reported_format: "Varies by team and location: a project with about a week to finish, a take-home programming assessment, and online assessments (HackerRank, a timed coding round with optimisation and test-writing follow-ups)"
time_box: "One report: about a week, worked in the evenings. Others: timed online tests (one July 2022 account: 60 minutes, one coding question and 15 multiple choice)"
last_reviewed: 2026-12-13
---

# ServiceNow take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/servicenow](https://thita.ai/take-home-assignments/servicenow?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an incident tracker with service-level timers. An incident has an id, a priority (1 to 4), an opened timestamp, a state (new, in progress, resolved) and an assignment group. Each priority has a response target and a resolution target, measured in business minutes (Monday to Friday, 09:00 to 17:00 in a single time zone, ignoring holidays).

### Requirements

1. `due_at(opened, minutes)` returns the timestamp that is that many business minutes after `opened`, skipping nights and weekends.
2. `breaches(incidents, now)` returns incidents whose response or resolution deadline has passed and that are not yet in the needed state, sorted by how overdue they are.
3. `escalate(incident, now)` raises the priority by one level the first time it breaches, once only.
4. State transitions are validated: resolved incidents cannot return to new.
5. Tests for an incident opened at 16:50 on Friday, one opened on Saturday and one that spans a whole weekend.

### Stretch goals

- Make `breaches` run in time proportional to the number of breached incidents by keeping incidents in a heap ordered by deadline. Measure against the naive version.
- Add holidays as an input.
- Add a second assignment group with a different working calendar.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Business-time arithmetic correct at day edges |
| Optimisation | You can state the cost and improve it with evidence |
| State handling | Invalid transitions rejected |
| Tests | Weekend, start-of-day and end-of-day cases |
| Communication | Assumptions, such as the time zone, written down |

### Time box

Four hours. If you were given a week, add a design note on persistence and scale.

### How to submit to yourself

First write the tests, then the code. Then profile with ten thousand incidents and write one paragraph on what you measured.

## How to stand out

1. If the assessment includes a follow-up to optimise or test, build for both: start simple, keep the tests, then improve with a measurement.
2. Write business-time rules in one function and test its edges heavily.
3. Make invalid states unrepresentable or loudly rejected.
4. Read the instructions on tools: one reviewer says LLM tools were allowed on an assessment; do not assume that for yours, and do not use any the instructions forbid.
5. Be ready for fundamentals questions too (databases, JavaScript, programming basics) since reviewers mention them.
6. For a week-long project, use the time on quality and a README, not on extra features.
7. Ask your recruiter which assessment format your team uses, since reviews differ by team and year.

## What candidates report

ServiceNow is the enterprise workflow platform. Several anonymous Glassdoor reviews mention take-home projects or online coding assessments, and they differ by team,
location and year. We found no official description.

| | |
|---|---|
| Roles | Software engineer, including internships |
| Stack | JavaScript and databases are named for one assessment; otherwise not stated |
| Time box | About a week for one project; timed online tests elsewhere |
| Deliverable | A project; or solutions on an online assessment platform; or a timed round with an optimisation and test-writing follow-up |
| How it is graded | Not stated. One reviewer says the difficulty was moderate |

**What recurs.** An online assessment or project before the technical rounds. After that, recruiter call, one or more technical interviews and a hiring manager conversation.

**What is a single report.** The project with a week to finish; an assessment where, according to one reviewer, no LeetCode-style problems appeared and use of LLM tools was permitted; problems such as finding closest locations or the longest consecutive sequence; internship prompts like designing a vending machine. Most reviews are undated in the snippets and some look very old, so old reports may not apply. No primary source states a format.

**What we could not find.** The content of the project and how it is reviewed.

### Sources

- [Glassdoor interview reviews for ServiceNow](https://www.glassdoor.com/Interview/ServiceNow-Interview-Questions-E403326.htm), seen via search 2026-12-13 (the page did not load for our fetcher; snippets mostly undated): a project with about a week to complete (apparently an older review), a recent-looking take-home programming assessment within a multi-stage process, an online assessment with no LeetCode-style problems where LLM tools were permitted, and a timed coding round with an optimise-and-write-tests follow-up. Each is a single reviewer.
- [Naukri Code360: ServiceNow interview experience, July 2022](https://www.naukri.com/code360/interview-experiences/servicenow/interview-experience-by-samridhi-garg-jul-2022-exp-0-2-years), July 2022, seen via search (snippet only), read 2026-12-13: a 60-minute test with one coding question and 15 multiple-choice questions.
- [Educative: ServiceNow interview questions](https://www.educative.io/courses/servicenow-interview-questions), undated, read 2026-12-13 (search snippet only): general question topics

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/servicenow-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

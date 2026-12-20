---
company: Splunk
slug: splunk
reported_format: "Multi-day take-home project (3 days reported) followed by a phone interview about your code; instructions sometimes unclear"
time_box: "3 days (2021 principal engineer); a technical support take-home (Jan 2025) reportedly took 40+ hours"
last_reviewed: 2026-12-13
---

# Splunk take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/splunk](https://thita.ai/take-home-assignments/splunk?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a mini log search engine. It loads log lines, then runs a pipeline query such as `status=500 | count by host | sort -count | head 3` against them, printing a small table.

### Requirements

1. Parse lines of `key=value` pairs, tolerating bad lines.
2. Support filter (`field=value`, `field>number`), `count by`, `sort`, and `head`.
3. Reject malformed queries with a clear error that points at the stage.
4. Tests and `NOTES.md` on an index for large logs.

### Stretch goals

- Time ranges with relative syntax such as `last 15 minutes` with an injectable clock.
- A `stats avg(field) by host` stage.
- Streaming evaluation so that `head` stops reading early.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Each stage matches hand-computed output |
| Design | Parser, stages and executor separate |
| Tests | Bad lines, empty results, ties in sort |
| Notes | Index and memory story |

### Time box

Four hours, and prepare an explanation of scaling.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Reply to an unclear brief with questions, and record the answers; a recent report found contradictions.
2. Check that every tool and API named in the brief still exists before starting.
3. Be ready to explain your code on the phone; one candidate says the interviewer focused on that.
4. Write a short section on how the solution scales; one reviewer's follow-up discussed it.
5. Budget your time; one report took three days.
6. Ask about the expected feedback timeline when you submit.
7. Keep the project runnable with one command.

## What candidates report

Splunk reviewers describe a take-home project followed by an interview that discusses it. Reports are few, mostly for senior roles, and skew negative on clarity and follow-up.

| | |
|---|---|
| Roles | Principal software engineer, full-stack engineer, technical support engineer |
| Stack | A React app task with a tool deprecated since February 2025 in a recent report; a backend build needing third-party API access in another |
| Time box | Three days for a principal engineer (2021); about five hours for a coding exercise in another report; 40+ hours for a support role (Tokyo, Jan 2025) |
| Deliverable | A project, then a conversation about the code and how it scales |
| How it is graded | Unknown |

A recent reviewer (2025 or later, since the brief names a tool deprecated in Feb 2025) received an invitation with little
context and a document describing the task; the React brief contradicted itself. A 2015 candidate says the phone
interview after submitting was mostly about explaining the code, and felt the interviewer had not looked at it. A
candidate for a frontend role was asked to build a backend and found the third-party API access hard to manage.
Several complain of slow or missing responses.

Caveats: all of this is anonymous Glassdoor material seen as search snippets, mostly for senior roles, and the
three-day figure is from 2021. No official Splunk page describes the process. Confidence is low.

### Sources

- [Glassdoor interview listing for Splunk, Glassdoor](https://www.glassdoor.com/Interview/Splunk-Fullstack-Engineer-Interview-Questions-EI_IE117313.0,6_KO7,25.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): undated full-stack take-home reports, a 2021 principal engineer three-day project, a 2015 phone interview about submitted code and a recent report with a contradictory brief; individual review IDs are not cited because we could not confirm which page holds which claim; a support take-home reported to take more than 40 hours (review dated Jan 2025, Tokyo)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/splunk-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

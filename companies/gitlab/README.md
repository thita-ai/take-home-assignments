---
company: GitLab
slug: gitlab
reported_format: "Official handbook: a CodeSignal take-home assessment (Backend, Frontend or SRE) sets the technical bar (a process the handbook says is initially tested in India only), then two live CodeSignal technical interviews, a hiring-manager interview and a debrief; an older merge-request review interview is still documented"
time_box: "The handbook gives up to an hour of preparation for the older merge-request interview and a 90-minute call; no time stated for the CodeSignal take-home"
last_reviewed: 2026-12-13
---

# GitLab take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/gitlab](https://thita.ai/take-home-assignments/gitlab?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Part A. Build a merge-request approval engine. A project has rules such as "any change under `db/` needs one approval from the database group" and "every merge request needs two approvals, at least one from a code owner". Given a merge request (changed file paths, author, approvals so far) and the rules, decide whether it can merge and, if not, list exactly what is missing.

Part B. Review a deliberately flawed solution. Write a second, short implementation yourself with five planted problems (for example the author can approve their own change, a rule matches `db` but not `db/migrate`, a duplicate approval is counted twice). Then write a review of it as comments, the way you would on a real merge request, ordered by severity.

### Requirements

1. Rules are data (a list of dictionaries), not code. Path rules use prefix or glob matching.
2. The author never counts towards approvals. Repeat approvals from one person count once.
3. The result is a typed object: `can_merge`, plus a list of unmet requirements, each saying which rule and how many approvals are missing.
4. Unknown groups and malformed rules raise clear errors at load time.
5. Tests for each rule type and each planted-problem category.
6. Part B: a written review of at least five comments, each with severity, evidence and a suggested fix.

### Stretch goals

- Stale approvals: an approval is dropped if the file it covers changed afterwards.
- A dry-run mode that explains which approvers would satisfy the missing rules.
- A small command-line tool that reads a JSON merge request.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Author exclusion, deduplication and path matching are right |
| Clarity of output | Missing requirements are specific and actionable |
| Review quality | Comments are kind, evidenced, prioritised, with fixes |
| Tests | Each planted problem has a test that would have caught it |
| Communication | Notes explain decisions asynchronously, as the handbook prizes |

### Time box

Three hours: two for Part A, one for Part B (our own box; GitLab's merge-request interview is up to an hour of review plus a 90-minute call).

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Read the generalist hiring page and the technical interview page before anything else; they are the primary sources.
2. For CodeSignal, practise in the platform's editor under a timer, and in the language you know best, since the live rounds let you choose.
3. For a merge-request review, comment like a colleague: say what you saw, why it matters, and what you suggest. Order by severity.
4. Do the asynchronous part early. The handbook asks for completed review notes at least 24 hours before the call.
5. In the live code-writing half, run the existing tests first and write one before you change behaviour.
6. Use AI if you wish, since GitLab says it is encouraged, but be able to explain every line you submit.
7. Remember the hiring-manager round scores engineering judgement and behaviour, not only code.

## What candidates report

GitLab publishes its hiring process in its public handbook, so this page leans on primary sources. The current generalist engineering process starts with a CodeSignal take-home. An older, still documented technical interview is built around reviewing a merge request. The practice task combines both: a small approval-rules engine and a review exercise.

| | |
|---|---|
| Roles | Engineering roles hired through the generalist process; assessments are split into Backend, Frontend and SRE |
| Stack | You choose your language in the live CodeSignal interviews; the older merge-request interview is tailored to the role and, stack not stated in the sources we read |
| Time box | Handbook: up to an hour to review the merge request beforehand, then a 90-minute call; CodeSignal take-home length not stated |
| Deliverable | A passed assessment; for the older format, a written review plus code written live |
| How it is graded | Shared rubric scored on shared engineering competencies, not on stack familiarity |

The handbook's generalist engineering page (last modified 20 October 2026) says the process "is being initially tested in India only", so treat it as unconfirmed elsewhere. It lists the stages: recruiter screen, CodeSignal take-home, two live technical interviews on CodeSignal with shared questions and a shared rubric, a hiring-manager interview on behaviour and engineering judgement, then a debrief. It says the take-home replaces the previous merge-request-based assessment and that candidates who do not pass leave before live interviews. Interviewers are told to score the shared engineering bar and not an exact match to a team's language or tools.

The technical-interview page describes the older format: a merge request to a small application made for the interview, sent at least 72 hours before the call, which candidates are encouraged to spend up to an hour reviewing and to finish at least 24 hours ahead. The call is 90 minutes: you walk through your review and write some code to improve the merge request. It says AI use is encouraged, per GitLab's guidelines, and that candidates are no longer asked to work on live issues. Glassdoor reviews from 2025 (seen only as search snippets) describe a screening call, a take-home pull request in the GitLab ecosystem, then a technical interview that walks through it; some of those may reflect the older flow.

### Sources

- [Generalist Engineering Hiring, GitLab Handbook](https://handbook.gitlab.com/handbook/engineering/workflow/hiring/generalist-hiring/), last modified 2026-10-20, read 2026-12-13: "initially tested in India only", stages, CodeSignal take-home, replacement of the merge-request assessment, shared rubric
- [Technical Interviews, GitLab Handbook](https://handbook.gitlab.com/handbook/hiring/interviewing/technical/), read 2026-12-13: merge-request interview, 72-hour notice, up to an hour of review, 90-minute call, AI use
- [Candidate Handbook Page, GitLab Handbook](https://handbook.gitlab.com/handbook/hiring/candidate-faq), read 2026-12-13: overall interview stages, assessment and technical interview required for certain roles
- [Glassdoor interview listing, GitLab](https://www.glassdoor.ca/Interview/GitLab-Interview-Questions-E1296544.htm), 2025 reviews, seen via search 2026-12-13 (snippet only, page returned 403): take-home pull request followed by a walkthrough

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/gitlab-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

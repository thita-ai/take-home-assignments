---
company: Box
slug: box
reported_format: "Two-week take-home for interns (Box tech blog, March 2020, page not readable; search summary only); full-time loops reported without a take-home"
time_box: "two weeks, scoped at about 10 hours (intern take-home)"
last_reviewed: 2026-12-13
---

# Box take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/box](https://thita.ai/take-home-assignments/box?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Model a tiny cloud drive. Folders contain files and folders. Users and groups can have `viewer`, `editor` or `owner` permissions on any node, and permissions inherit down the tree unless a node explicitly overrides them. Implement `can(user, action, path)` for `read`, `write` and `share`, plus `move(path, new_parent)` that changes inherited permissions correctly.

### Requirements

1. Inheritance: a user's effective role on a node is the nearest explicit grant on the path to the root, taking the highest role among direct and group grants at that node.
2. Moving a node must not leave stale cached permissions.
3. Cycles are rejected: you cannot move a folder into its own descendant.
4. Tests for each rule, and a `NOTES.md` on how you would index permissions for a million nodes.

### Stretch goals

- Explicit deny entries that override inherited allow.
- Link sharing with an expiry time.
- An audit log of every permission check result.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Inheritance, groups and moves behave exactly as specified |
| Modelling | A tree structure that makes the common query cheap |
| Tests | Edge cases: root, deep paths, moves, cycles |
| Communication | Notes explain caching and indexing choices |

### Time box

The intern take-home was scoped at about ten hours over two weeks. Give yourself four to six hours on this one and write down what you cut.

### How to submit to yourself

Run your tests and then explain the code to a friend as the walkthrough would: where is each rule enforced, and how would you add a new action.

## How to stand out

1. Prepare for the walkthrough: you will be asked to add or change something live.
2. Use the office-hours idea: ask clarifying questions early if the process allows.
3. Start from the provided boilerplate and keep to its conventions.
4. Keep the design simple enough to extend in a few minutes.
5. Write a short README with how to run it and what you would do next.
6. For full-time loops, prepare a design problem such as an elevator system.
7. Manage the two-week window by finishing a working version in the first few days.

## What candidates report

Box, the cloud content management company, has a documented take-home for interns: its engineering blog says it replaced the technical phone interview with a two-week take-home. Full-time reports describe live rounds. Confidence is low: the official post is from March 2020, more than two years old, covers interns only and returned an error when we tried to open it, so we rely on a search summary; recurring Glassdoor snippets agree with it. Full-time roles: no take-home reported.

| | |
|---|---|
| Roles | Software engineering interns (take-home); full-time engineers (live loop, no take-home reported) |
| Stack | Not stated; boilerplate and utility code was provided in later versions |
| Time box | Two weeks to return it; first version scoped at about 10 hours |
| Deliverable | A working program, then a call and a code walkthrough with an engineer |
| How it is graded | Not stated; reports mention adding extra functions during the walkthrough |

Per a search summary of the Box tech blog post (March 2020; the page itself would not load), the first version was scoped at about ten hours, later versions added boilerplate and utilities to shorten it, and engineers ran office hours and Q&A. Glassdoor snippets describe an online assessment (about two hours in a 2023 report), the take-home, a call and a code review with an engineer. One report says the task was building a simplified board game, shogi. A 2025-2026 full-time report describes four interviews with no take-home: behavioural, hiring manager, a design round (an elevator system) and live algorithm coding.

### Sources

- [Intern Interviewing Re-Invented (Box tech blog, Medium)](https://medium.com/box-tech-blog/intern-interviewing-re-invented-f2763577bad5), read 2026-12-13, dated March 2020 (per a search result; the page itself returned HTTP 403 when fetched): the take-home replaced the technical phone interview for interns, two weeks, with engineer office hours and Q&A; the roughly 10-hour scoping and the later boilerplate come from search summaries and are unconfirmed
- [Box interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Box-Interview-Questions-E254092.htm), read 2026-12-13 (search snippets only; reviews dated from 2019 to 2026, individual dates not confirmed): Glassdoor interview reviews for Box, software engineering intern, describe an assessment, a 2-week take-home, a call and a code walkthrough; one mentions a shogi board game; a 2025 or 2026 full-time review describes four live interviews with no take-home; we could not confirm which review says which, so no review ID is cited

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/box-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

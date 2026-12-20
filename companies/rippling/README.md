---
company: Rippling
slug: rippling
reported_format: "Team-dependent take-home after the technical screen (a scoped service or feature with tests and a README), per third-party guides; not universal"
time_box: "about 3 hours planned, 4 to 6 hours for some senior roles (guides)"
last_reviewed: 2026-12-13
---

# Rippling take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/rippling](https://thita.ai/take-home-assignments/rippling?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small paid-time-off (PTO) balance engine as a library with a thin command-line wrapper. Employees accrue leave over time under a policy, request days off, and a manager approves or denies. Use any language, about three hours.

### Requirements

1. `accrue(employee, as_of_date)` adds leave according to the employee's policy (for example 1.5 days per full month served), without double-counting if called twice for the same date.
2. Policy is data: accrual rate, maximum balance (accrual stops at the cap), and a yearly carry-over limit. Changing policy must not require code changes.
3. `request(employee, start, end)` counts only weekdays, rejects a request that would take the balance below zero, and creates a pending request; only the employee's manager can `approve` or `deny` it.
4. `balance(employee, as_of_date)` returns the available balance, with pending requests held back.
5. A README with a one-command way to run tests, your assumptions and how you would store this in a database.

### Stretch goals

- Add public holidays from a stubbed calendar that do not consume balance.
- Add an audit trail that lets you replay every balance change.
- Add idempotent requests using a client-supplied id.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Accrual and cap rules applied in a stated order, weekday counting exact |
| Design | Policy as data; the engine knows no policy names |
| Tests | Boundary balances, year rollover, wrong manager, repeated accrual |
| Communication | Short README with a run command and trade-offs |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this company because the stack is your choice. Write tests in your language's standard framework and give the README a single test command. Self-check list:

- a request for exactly the available balance is accepted, half a day more is rejected;
- accruing twice for the same date adds leave once;
- a manager of someone else cannot approve;
- a policy change in data changes the cap without code edits.

## How to stand out

1. Ask the recruiter whether your team uses a take-home, how long it should take and whether AI tools are allowed. A guide notes that no Rippling page states an AI rule.
2. Provide a single command to run everything. One guide says a simple run command and strong test tooling matter.
3. Show judgment: a smaller, correct, tested solution beats a larger one.
4. Keep policy as data where the domain changes often, as it does in HR and finance systems.
5. Write a README with decisions and what you would do next, particularly for storage.
6. Prepare for algorithm questions too; reviews mention classic problems such as the median of two sorted arrays.
7. Use your hours; if the guide's 3 hour figure applies, finish in that time and say what you cut.

## What candidates report

Third-party guides say Rippling adds a take-home on some teams: a scoped build with tests and a README. No official page describes it, and Glassdoor reviews mostly mention algorithm questions.

| | |
|---|---|
| Roles | Software engineers; longer exercises for some senior or staff roles (guides) |
| Stack | Your choice is implied; guides say a simple run command and strong test tooling matter more than the language |
| Time box | Plan about 3 hours; one guide says 4 to 6 hours for senior roles |
| Deliverable | A small service or feature with tests and a short README |
| How it is graded | Judgment more than cleverness, per one guide |

**What guides say.** Two prep sites describe the take-home as team dependent, placed after the technical screen, substantial but not exotic, and graded on judgment. One advises asking for the full list of rounds in writing at the recruiter stage and notes it found no Rippling page stating a rule on AI tools.

**What reviews say.** Glassdoor reviews mostly mention algorithm-style coding questions such as the median of two sorted lists. One review describes a delivery-management or expense-validation prompt; it is unverified. We could not read the full guides.

### Sources

- [Rippling take-home assignment: what to expect and a 3-hour plan (Ophy)](https://ophyai.com/blog/company-guides/rippling-take-home-assignment-interview), read 2026-10-10 version on 2026-12-13, dated 2026-10-10: no published policy; some engineering teams only; a few hours is commonly cited; asynchronous scoped build with tests and a README, then a conversation: team-dependent take-home, scope and grading
- [Rippling interview process 2026 (Ophy)](https://ophyai.com/blog/company-guides/rippling-interview-guide), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): stages and timeline
- [Rippling interview guide 2026 (TechInterview)](https://www.techinterview.org/companies/rippling/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): second guide to the process
- [Glassdoor interview reviews for Rippling](https://www.glassdoor.com/Interview/Rippling-Interview-E2521509.htm), seen via search snippets 2026-12-13, individual reviews undated: anonymous review of questions

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/rippling-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

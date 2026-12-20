---
company: Supabase
slug: supabase
reported_format: "Remote, 1:1 video calls of 20 to 45 minutes (official); a take-home for senior and staff roles, 4 to 6 hours on a realistic engineering problem (guides)"
time_box: "4 to 6 hours (one guide); optional at lower levels (another guide)"
last_reviewed: 2026-12-13
---

# Supabase take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/supabase](https://thita.ai/take-home-assignments/supabase?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a small policy engine that decides whether a user may read, insert, update or delete a row, in the style of row-level security. Policies are data: each has a table, an action and a condition over the row and the user, written in a tiny expression language you design. Use any language; a typed language shows well. About five hours, with a real write-up.

### Requirements

1. Design and parse a small expression language: comparisons between `row.<column>` and `user.<field>`, `and`, `or`, `not`, and `in`.
2. `check(user, action, table, row)` returns allow or deny with the matching policy name; default is deny; multiple matching policies combine with OR.
3. `filter(user, table, rows)` returns only rows the user may read, evaluating each safely (no `eval` of untrusted text).
4. Error messages for invalid policies name the policy and the position.
5. A write-up (README) of at least a page: language grammar, evaluation model, security considerations and one limitation.

### Stretch goals

- Compile a policy to a SQL `WHERE` fragment with parameters and prove it matches your evaluator on random data.
- Add a `with check` rule for inserts and updates.
- Benchmark `filter` on 100000 rows and optimise.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Default deny, OR combination, boundary cases in the grammar |
| Security | No code execution from policy text; parameters, not string splicing |
| Tests | Randomised comparison between two evaluation paths |
| Communication | A clear written explanation, since async communication is assessed |

### Time box

Five hours, inside the 4 to 6 hour range one guide gives.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- with no matching policy the answer is deny;
- two policies, one matching: allow with the matching policy's name;
- a malformed policy gives an error naming it and the position;
- a policy containing an attempt to run code is rejected, not executed;
- your write-up explains what the engine cannot express.

## How to stand out

1. Treat the write-up as part of the deliverable; guides say it counts heavily and that async communication is assessed.
2. Ask whether the take-home applies to your level; guides say it is mainly for senior and staff roles.
3. If the task builds on open source, read the project's contribution norms and keep your change small and well described.
4. Prefer Postgres-native thinking where relevant: constraints, transactions, row-level security.
5. Show security awareness: parameterised queries, no eval, default deny.
6. Remember the calls are 1:1 and short (20 to 45 minutes); practise explaining your work crisply.
7. Plan for a remote working style: say how you would collaborate asynchronously on this task.

## What candidates report

Supabase's careers page describes a fully remote process with short 1:1 calls. Several third-party guides say a take-home appears mainly for senior and staff roles and that the write-up counts heavily. The official page only describes call length; the take-home comes from third-party guides (undated, one rate-limited when re-checked).

| | |
|---|---|
| Roles | Senior and staff engineers mainly; optional at junior levels (guides) |
| Stack | Often built on Supabase's open source foundations, including Postgres; one guide says extending an open source library |
| Time box | 4 to 6 hours of work (one guide) |
| Deliverable | Code plus a write-up; reviewers assess async communication |
| How it is graded | Not published; guides say the write-up counts heavily |

**Official.** Supabase's careers page says its process is fully remote, with communication by email or video chat on Google Meet, and that its calls are 1:1 and usually 20 to 45 minutes.

**Third-party.** Guides describe a recruiter screen, a technical screen, a take-home and team or founder interviews. They say the take-home is mainly for senior and staff roles, that it involves extending an open source library or building on one of Supabase's foundations, that one guide estimates four to six hours, and that reviewers assess asynchronous communication. We found no paid trial.

### Sources

- [Supabase careers](https://about.supabase.com), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): official: fully remote process with 1:1 calls of 20 to 45 minutes
- [Supabase interview guide 2026 (TechInterview)](https://www.techinterview.org/companies/supabase/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): take-home for senior and staff roles
- [Supabase interview prep 2026 (JobsByCulture)](https://jobsbyculture.com/blog/supabase-interview-prep-2026), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): process stages and write-up emphasis
- [Supabase's interview process 2026 (TechPrep)](https://www.techprep.app/blog/supabase-interview-process), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): stages and timeline

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/supabase-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Databricks
slug: databricks
reported_format: "Varies by role and year: a command-line query parser (2020), a heavy SQL, pipeline and MLflow task (2022), long tasks for solutions roles"
time_box: "about 3 hours intended in a 2020 report; about 40 hours spent in a 2022 report"
last_reviewed: 2026-12-13
---

# Databricks take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/databricks](https://thita.ai/take-home-assignments/databricks?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/compact.py` merges sorted runs of `(key, value)` records. Runs are given oldest first, and a value of `None` is a
tombstone meaning the key was deleted. The baseline returns every record in key order. Turn it into a proper compaction
step: newest record per key wins, tombstones disappear, and a lazy version that never builds the whole result in memory.

### Requirements

1. Keep the baseline tests green. Add tests for each rule you add.
2. Raise `RunError` for a run that is not sorted, and say which run.
3. Never mutate the input runs.
4. `NOTES.md`: complexity, what you deliberately left out, and how you would handle runs that do not fit in memory.

### Stretch goals

- `compact(runs)` with newest-wins and tombstone dropping (`STRETCH=1 make test`).
- `merge_iter(runs)`: a lazy k-way merge with a heap that works on generators.
- Keep tombstones when compacting only some of the runs, and explain why that is necessary.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Ties, empty runs, a key deleted and then rewritten, single-run input |
| Design | Validation, merge and policy (newest wins, tombstones) separated |
| Tests | One test per rule plus randomised comparison against a brute-force version |
| Notes | Honest complexity and a scaling story |

### Time box

Three hours, the same as the intended time in the 2020 report. Write the notes in the last 20 minutes.

### How to submit to yourself

```
cd companies/databricks/starter
make test
STRETCH=1 make test
```

## How to stand out

## How to stand out

1. Write down the rule for duplicate keys before coding. Newest wins is a policy, not an accident.
2. Separate validation, merging and policy. Databricks is a data-engine company, so engine structure reads well.
3. Show an early-exit path: a lazy merge says how you think about scan cost.
4. Say how you would test against a brute-force reference on random inputs.
5. State the time you spent. Reviewers reported tasks that ran far past the stated length; an honest number helps.
6. Keep the submission small and runnable with one command.

## What candidates report

Databricks candidates report take-homes of very different shapes depending on role and year, so we cannot name one format.
The reports are anonymous Glassdoor and Jointaro reviews, and the most detailed one is from 2020. We found no Databricks
page describing the process. If you were invited to one, the invitation overrides this page.

| | |
|---|---|
| Roles | Software engineer (2020), data and solutions roles (2022) appear in different reports |
| Stack | 2020 software engineer report: a command-line query parser; 2022 report: SQL, pipeline optimisation, software engineering and MLflow |
| Time box | About 3 hours intended in the 2020 report; a 2022 candidate says about 40 hours went in |
| Deliverable | Working code or analysis, sometimes presented afterwards |
| How it is graded | Unknown. Several reviewers say they received no feedback |

In the 2020 report the spec arrived on the scheduled date together with an engineering contact for questions, and the
candidate reported no dealbreakers in their own implementation but a long silence afterwards. A separate 2020 review
describes no confirmation of receipt and no feedback. What recurs is a mismatch between intended and actual effort, and
silence afterwards. That is anecdotal and self-selected, since unhappy candidates are likelier to post, and Databricks
publicly replied on Glassdoor to at least one review that it aims for an exceptional candidate experience. Plan your own
time limit before you start.

### Sources

- [Glassdoor: Databricks interview reviews](https://www.glassdoor.com/Interview/Databricks-Interview-Questions-E954734.htm), read 2026-12-13 (seen via search, review pages not opened, no review IDs cited): a July 2020 software engineer review with a command-line query parser take-home of about 3 hours and a long gap in communication; a separate 2020 review with no feedback; a 2022 review of about 40 hours spent and no grade; a 2022 Charlotte review of a heavy SQL, pipeline, software engineering and MLflow take-home
- [Jointaro: Databricks interview experiences](https://www.jointaro.com/interviews/companies/databricks/), read 2026-12-13 (seen via search, listing only): the July 2020 software engineer II report appears here too; dates are the reviewers' own

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/databricks-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

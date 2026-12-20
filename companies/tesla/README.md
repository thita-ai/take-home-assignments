---
company: Tesla
slug: tesla
reported_format: "Team-dependent; one source says Tesla eliminated take-homes company-wide, while older and snippet-only reports mention data tasks"
time_box: "4 hours in one report, about 1.5 hours in another; no official figure"
last_reviewed: 2026-12-13
---

# Tesla take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/tesla](https://thita.ai/take-home-assignments/tesla?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A service centre books jobs into bays. Jobs arrive as CSV: `job_id,start,end` (integer minutes, half-open, so a job ending at 60 and one starting at 60 can share a bay). Write `schedule(csv_text)` in `starter/bays.py` that assigns every job to a bay with no overlap in a bay, using as few bays as possible. The baseline works only when rows are sorted and well formed, and it scans every open bay for each job.

### Requirements

1. No two jobs in one bay overlap; touching jobs may share.
2. The number of bays is the minimum possible.
3. Add a `NOTES.md` listing the input problems you found and how you decided to handle each.

### Stretch goals

- Rows can arrive in any order.
- Malformed rows (non-numeric, blank, end not after start) are skipped and counted in a `skipped` field of the result.
- Handle three thousand overlapping jobs without scanning every open bay for each one (the test counts executed lines, not seconds).
- Explain in the notes why the greedy answer is optimal.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Hand-checkable examples pass; boundaries (touching jobs) are right |
| Robustness | Bad rows never crash the run and are never silently lost |
| Design | Parsing, validation and assignment are separable and testable |
| Communication | Notes explain every assumption about the data |

### Time box

Four hours, the figure one report gives. Stop there and write the notes.

### How to submit to yourself

```
cd companies/tesla/starter
make test                 # baseline passes
STRETCH=1 make test     # fails until unsorted rows, bad-row counting and scale are handled; the optimality argument goes in NOTES.md
```

## How to stand out

1. Ask what an empty or zero-length job means before coding. Write the answer in your notes.
2. Check the boundary by hand: jobs that touch at minute 60 share a bay. Put that example in the README.
3. Never drop a bad row without counting it; a reviewer will ask how many were lost.
4. Keep parsing separate from assignment and test it with tiny inline CSV strings.
5. Say what your complexity is and why a heap beats scanning every bay.
6. Name the invariants (no overlap in a bay, every job assigned) and test them.
7. If the invitation mentions a language or CoderPad, follow it; ask the recruiter about AI-tool rules first.

## What candidates report

Tesla publishes nothing about its engineering process, and the sources disagree. An Exponent guide (now hosted on aced.io, "last updated 2 months ago", no calendar date) says Tesla "eliminated them company-wide roughly a year and a half ago". An aced.io guide says Tesla has "largely moved away" from take-homes, with some teams possibly still using them. Older candidate posts, which we saw only as search snippets and could not date, describe a take-home for some data and backend teams. Confidence is low: treat everything below as anecdote, and assume a live technical screen is the likelier format today.

| | |
|---|---|
| Roles | Software and data engineering, varies by team |
| Stack | Not stated; the reports mention CSV processing, log aggregation and validation |
| Time box | One snippet says 4 hours; another a timed challenge of about 1.5 hours. No official figure |
| Deliverable | Working code; one guide says code quality is reviewed as well as correctness |
| How it is graded | Unknown |

Where the sources agree is that the process depends on the team and that the recruiter tells you in advance if a round is technology-specific. Specific tasks (CSV parsing and re-output, log aggregation, data validation, an API or pipeline design exercise, a shortest-path-between-chargers problem) each come from one source. A "10 to 12 hours for a data-structure library" figure circulates, but it comes from a comment attributed to a Tesla employee, not from a candidate who did the task, so we do not treat it as a reported time box.

### Sources

- [Tesla software engineer interview guide (aced.io)](https://www.aced.io/guides/tesla-software-engineer-interview), read 2026-12-13, page undated but marked 2026: "Tesla has largely moved away from take-home assignments in favor of onsite technical interviews"; a technical screen of about 60 minutes live; some teams may still use take-homes
- [Tesla interview process (Exponent, now on aced.io)](https://www.aced.io/blog/tesla-interview-process), read 2026-12-13, "last updated 2 months ago", no calendar date: says Tesla eliminated take-homes company-wide roughly a year and a half before the update
- [Tesla interview discussions (Blind company page)](https://www.teamblind.com/company/Tesla), seen via search snippets, undated, read 2026-12-13: posts mention a take-home for some teams; we could not confirm the content of any single post
- [Tesla interview experiences (1point3acres interview section)](https://www.1point3acres.com/interview), seen via search snippets, undated, read 2026-12-13: a data platform take-home and a 1.5-hour challenge were mentioned; we could not confirm the exact thread

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/tesla-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

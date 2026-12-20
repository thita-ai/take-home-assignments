---
company: Snowflake
slug: snowflake
reported_format: "Mostly a live 60-minute HackerRank/CoderPad screen; an isolated Glassdoor report of a take-home migrating stored procedures with a conversion tool"
time_box: "unknown for take-homes; the live technical screen is reported as 60 minutes"
last_reviewed: 2026-12-13
---

# Snowflake take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/snowflake](https://thita.ai/take-home-assignments/snowflake?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/loader.py` splits each line on commas, casts the fields by a schema, and returns the good rows plus a list of
rejects with line numbers. It breaks on fields that contain commas. Make it a careful loader.

### Requirements

1. Never silently drop or alter data: every input line ends up in `good` or in `rejects` with a reason.
2. Handle quoted fields that contain commas, and doubled quotes inside them.
3. Add an `on_error_limit` that aborts the load with `LoadAborted` once that many rejects are seen.
4. `NOTES.md`: why `split(",")` breaks, and what a proper tokeniser state machine buys.

### Stretch goals

- Implement `summarize(good, rejects)` returning a line such as `1 loaded, 1 rejected (line 2)`.
- A dry-run mode that reports what would be rejected without building rows.
- Infer the schema from the first 100 lines and say how it can be wrong.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Quoted commas, empty fields, trailing newlines, wrong field counts |
| Design | Tokeniser separate from casting, errors as data not exceptions |
| Tests | Tricky inputs: quotes, empty lines, a million-row generator that is not materialised |
| Honesty | Rejects carry line numbers and reasons |

### Time box

Three hours.

### How to submit to yourself

```
cd companies/snowflake/starter
make test
STRETCH=1 make test
```

## How to stand out

## How to stand out

1. Treat loading as a correctness problem: list what could silently change meaning.
2. Build a tokeniser; split-on-comma solutions fail on quoted fields.
3. Keep errors as data (line number plus reason) so a load can finish and report.
4. Emit a report of what was rejected; data teams review it.
5. Know Snowflake basics (warehouses, `COPY INTO`, semi-structured `VARIANT`) if a SQL-heavy task is likely.
6. Ask the recruiter about tooling and AI policy before starting.
7. Write down what you did not verify.

## What candidates report

Both guides we could read say Snowflake does not typically use a traditional take-home; the technical screen is live. A few
candidates mention a take-home tied to the product, so we document that and say plainly that it is rare in what we found.

| | |
|---|---|
| Roles | Software engineer (live screen), sales engineering and data roles (isolated take-home reports) |
| Stack | One Glassdoor report: migrating stored procedures with Snowflake's conversion tooling; another report mentions Spark (search snippet only) |
| Time box | Unknown for take-homes; the live technical screen is 60 minutes |
| Deliverable | Migrated code or a working job |
| How it is graded | Unknown |

A University of Miami career blog (dated 14 May 2026) says Snowflake "doesn't typically use a traditional take-home": a
recruiter or hiring manager screen, a live 60-minute coding and/or system design assessment on HackerRank or CoderPad, then
a final round of three to five panel interviews, with a 30-minute tech talk for senior (IC5+) candidates. The Aced guide
(formerly Exponent, no publication date, a 2026 page) says the same. Neither mentions a two-hour, three-problem test, so we
dropped that claim.

### Sources

- [Glassdoor: Snowflake interview reviews](https://www.glassdoor.com/Interview/Snowflake-Interview-Questions-E928471.htm), read 2026-12-13 (seen via search, review pages not opened, no review IDs cited; review date unconfirmed): an isolated take-home migrating stored procedures
- [Aced (formerly Exponent): Snowflake interview process](https://www.aced.io/blog/snowflake-interview-process), read 2026-12-13 (page loaded; no publication date shown, "last updated 2 months ago", 2026 page): no traditional take-home; live 60-minute assessment on HackerRank or CoderPad
- [University of Miami career blog: Snowflake interview process](https://customcareer.miami.edu/blog/2026/05/14/get-a-job-at-snowflake-interview-process-and-top-questions/), read 2026-12-13 (page loaded; dated 2026-05-14): no traditional take-home, a 60-minute live screen, a 3-5 interview final round
- [Interview Query: Snowflake data engineer guide](https://www.interviewquery.com/guides/snowflake-data-engineer), read 2026-12-13 (page returned 429 when fetched, so snippet only; undated): data-role context

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/snowflake-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

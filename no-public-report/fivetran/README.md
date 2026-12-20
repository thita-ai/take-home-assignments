---
company: Fivetran
slug: fivetran
reported_format: "No confirmed software engineer take-home; a timed online assessment, two live coding rounds and a design interview are described, with take-homes in analyst and support roles"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Fivetran take-home assignment

## Practice assignment

*No public take-home has been reported for Fivetran; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/fivetran](https://thita.ai/take-home-assignments/fivetran?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Plan schema changes for a table copy. A pipeline copies a source table into a warehouse table. When the source schema changes, decide what to do to the warehouse table. A schema is a list of columns, each with a `name`, a `type` and `nullable`. Types are `smallint`, `int`, `bigint`, `text` and `varchar(n)`. Write `plan(old, new)` that returns an ordered list of actions the pipeline should take, as plain dicts, and nothing else (no database, no files).

### Requirements

1. A column only in `new` becomes `{"action": "add_column", "column": ...}`; the added column is always nullable in the warehouse, even if the source says otherwise, because existing rows have no value.
2. A column only in `old` is never dropped from the warehouse: it becomes `{"action": "soft_delete", "column": name}` (the warehouse keeps the history).
3. A type change within a widening chain (`smallint` to `int` to `bigint`, and `varchar(n)` to a larger `varchar(m)` or to `text`) becomes `widen_type`. Any other change (narrowing, `text` to `int`, `int` to `varchar`) becomes `needs_review` and is never applied automatically.
4. If a column disappears and another of the same type appears at the same position, also report `rename_suspected` with both names, in addition to the soft delete and the add. Never treat it as a rename on your own.
5. A column changing from nullable to not-null in the source is ignored (the warehouse stays nullable); not-null to nullable is ignored too. Say so in `NOTES.md`.
6. Output order is deterministic: adds, widenings, soft deletes, review items, suspected renames, each group in the order the columns appear in the schema that mentions them.
7. Tests for each rule, an unchanged schema (empty plan), and two schemas with the same columns in a different order (empty plan), plus `NOTES.md` on what you would need to store to make this idempotent when a run is repeated.

### Stretch goals

- Apply the plan to an in-memory warehouse schema and check the result is stable: planning a second time against the updated warehouse gives an empty plan.
- Handle several schema versions at once (a column added and then dropped between two syncs) by composing plans.
- Add a policy object so a team can choose that `needs_review` changes block the sync instead of being reported.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Each rule applies exactly when specified, and the order is the same on every run |
| Design | The type-compatibility rule is data (a table), not scattered conditionals; easy to extend with a new type |
| Tests | Reordered columns, a rename-looking change, a narrowing, an unchanged schema |
| Notes | Idempotency and what would be stored per sync discussed |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Treat communication as part of the answer: the company's own post (2020) stresses it, so narrate trade-offs.
2. Practise reading an unfamiliar codebase and extending it, which a 2026 guide lists as one live round.
3. Revise basic SQL and storage-engine ideas: parsing, planning, execution, storage.
4. For design interviews, prepare data-movement topics: delivery guarantees, retries, idempotency.
5. Write the failing-page test before the retry code.
6. Do not assume a take-home; ask the recruiter what applies to your role.
7. If a data-movement take-home appears, state your idempotency story in the README.
## What candidates report

We found no confirmed take-home for Fivetran software engineers. Candidates describe a timed online test, live coding, a design interview and behavioural rounds. Take-homes appear in other roles.

| | |
|---|---|
| Roles | Software engineer, software engineer II, SDET; analyst and support roles for the take-homes found |
| Stack | Not stated in any source we could read |
| Time box | Online assessment 60 to 90 minutes and live rounds of 45 to 60 minutes (techinterview.org, July 2026); the company post gives none that we could read |
| Deliverable | Live problems; no take-home for engineers in the guides we read |
| How it is graded | Unknown; the company post says communication is a heavy focus |

Fivetran's own post, "The software engineering interview at Fivetran", is dated 19 August 2020 and now returns a 404, so
we could not read it; a search result and a third-party summary say it describes two coding challenges and a design
interview and stresses communication. It is more than six years old. techinterview.org (updated 12 July 2026) describes a
recruiter screen, a timed HackerRank-style assessment, two live coding rounds (one on reading and extending an existing
codebase), a system design round on data movement, and a values round, with no take-home. A PracHub post (28 September
2026, dbt Labs team) describes an HR call, a hiring manager call, a design round and a coding round that asked for the
storage layer of a SQL engine. For other roles, a Glassdoor listing shows a take-home that built an API to pull data from
an Airtable account and wrote SQL queries; that is not an engineering role.

### Sources

- [Fivetran blog: The software engineering interview at Fivetran](https://fivetran.com/blog/software-engineering-interview), read 2026-12-13 (404 today; post dated 19 Aug 2020 per search results; we saw only a search summary): two coding challenges, a design interview, emphasis on communication
- [techinterview.org: Fivetran engineering interview](https://www.techinterview.org/post/3233476183/fivetran-engineering-interview/), read 2026-12-13, updated 12 Jul 2026: online assessment, two live coding rounds, design round; no take-home
- [PracHub: Fivetran software engineer interview, dbt Labs team](https://prachub.com/interview-experiences/fivetran-software-engineer-interview-experience-dbt-labs-team-stumped-by-a-sql-engine-disk-write-question), read 2026-12-13, published 28 Sep 2026 (interview Sep 2026): HR call, manager call, design round, SQL-engine coding round
- [Glassdoor interview reviews for Fivetran, seen via search, various dates](https://www.glassdoor.com/Interview/Fivetran-Interview-Questions-E1415980.htm), read 2026-12-13 (listing page; individual reviews not opened): four-part loop and a non-engineering Airtable API and SQL take-home

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/fivetran-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

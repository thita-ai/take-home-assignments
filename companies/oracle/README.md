---
company: Oracle
slug: oracle
reported_format: "A timed online assessment (often HackerRank, about two hours in one summary), then live coding and behavioral rounds; no take-home found"
time_box: "About two hours for the online assessment, per a prep-site summary"
last_reviewed: 2026-12-13
---

# Oracle take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/oracle](https://thita.ai/take-home-assignments/oracle?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a quota service for a cloud tenancy. Resources live in compartments arranged in a tree. A quota limits how many units of a resource (for example compute cores) can be used in a compartment, including all its descendants. A request to allocate units must be checked against every quota on the path to the root.

### Requirements

1. `create_compartment(name, parent)`, `set_quota(compartment, resource, limit)` and `allocate(compartment, resource, units)` returning success or a typed error naming the compartment whose quota blocked it.
2. A quota applies to the whole subtree; the effective limit is the tightest one on the path.
3. `release(compartment, resource, units)` and a `usage(compartment, resource)` that includes descendants.
4. Lowering a quota below current usage is allowed but blocks new allocations, and the response says so.
5. Moving a compartment to a new parent re-checks quotas on the new path and fails without partial changes.
6. Tests for deep trees, sibling isolation and a move that would breach a quota.

### Stretch goals

- Allocation is atomic across several resources in one call.
- Usage is kept as running totals per node so a query is cheap, with a test that the totals always match a recomputed value.
- An audit log of every successful change, in order.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Effective limit is the minimum along the path; moves are atomic |
| Design | Tree, quota and usage concerns separated; typed errors |
| Efficiency | Allocation cost is proportional to depth, not tree size |
| Tests | Deep tree, sibling isolation, quota lowered under usage, failed move leaves no trace |
| Communication | Notes explain the invariant for running totals |

### Time box

Three hours.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask which assessment platform and language apply, given that teams differ.
2. For OCI loops, prepare to reason about scale: what grows, what is shared, and what fails first.
3. Practise two-hour timed sessions, including multiple-choice style questions on fundamentals.
4. Prepare behavioral stories against the company's stated values; read them on its careers pages.
5. Keep your complexity statements specific, such as proportional to depth rather than to size.
6. If a presentation stage appears, rehearse a short project talk with one trade-off.

## What candidates report

We found no report of a take-home for Oracle engineering roles. Candidates describe a timed online assessment and then live rounds, with Oracle Cloud Infrastructure (OCI) loops reported to lean on scale and on the team's values. This page says that plainly and gives an original practice task on hierarchical quotas, the sort of problem a cloud platform has.

| | |
|---|---|
| Roles | OCI software engineers and other Oracle engineering roles (1point3acres, Glassdoor, Exponent) |
| Stack | Unknown; assessments are often on HackerRank, with variation by team |
| Time box | About two hours for the online assessment, according to a prep guide |
| Deliverable | Solved problems on a platform; no take-home reported |
| How it is graded | Unknown |

A prep guide describes a preliminary screen as a two-hour timed online skills assessment, often on HackerRank though teams vary, and says some candidates get multiple-choice tests. A Glassdoor account describes a recruiter call, one coding question with an engineer, then four back-to-back interviews: two coding and two behavioral. Another says coding covers algorithms and data structures. An OCI onsite write-up says the loop focused heavily on OCI scale challenges, and one Glassdoor report says behavioral questions focused on OCI values. A Glassdoor aggregate lists a presentation stage for a minority of reported interviews, with no statement that it is a take-home. All search snippets.

### Sources

- [Oracle software engineer interview, Exponent](https://www.tryexponent.com/guides/oracle-software-engineer-interview), page metadata dates it November 2026, read 2026-12-13: a two-hour online assessment, often HackerRank, with variation by team
- [Oracle OCI onsite software engineer interview experience, 1point3acres](https://www.1point3acres.com/interview/thread/1070811), undated, seen via search 2026-12-13 (snippet only): onsite loop focused heavily on OCI scale
- [Glassdoor listing: Oracle interview review, Glassdoor UK](https://www.glassdoor.co.uk/Interview/Oracle-Interview-Questions-E1737.htm), review date not shown in the snippet, seen via search 2026-12-13 (snippet only; page returned 403): recruiter call, one coding question, then four interviews, two coding and two behavioral

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/oracle-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

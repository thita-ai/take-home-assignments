---
company: PlanetScale
slug: planetscale
reported_format: "Third-party prep guides describe a take-home for many senior and staff roles, estimated at 4-6 hours on a database-adjacent task; no official PlanetScale description and no firsthand candidate account found"
time_box: "Prep-guide estimate only: 4-6 hours; unconfirmed"
last_reviewed: 2026-12-13
---

# PlanetScale take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/planetscale](https://thita.ai/take-home-assignments/planetscale?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a tiny durable key-value store with a write-ahead log. `put` and `delete` append a record to a log file before they change the in-memory table; on start-up the store rebuilds its state by replaying the log. The log can end with a half-written record after a crash, and the store must recover cleanly. Periodically the store compacts the log into a snapshot.

### Requirements

1. Each log record carries a length and a checksum; replay stops at the first record that fails its checksum or is truncated, and the store reports how many records it discarded.
2. `put`, `delete` and `get` behave correctly across a restart, including a delete of a key that was written before the last snapshot.
3. Compaction writes a new snapshot and swaps it in atomically, so a crash during compaction loses nothing.
4. A corrupted record in the middle of the log (not at the tail) raises a clear error naming the byte offset instead of silently dropping later writes.
5. Deterministic behaviour: same log, same state.
6. Tests that simulate a crash by truncating the log at every byte offset of the last record.

### Stretch goals

- Group commit: batch several writes behind one flush and show the ordering guarantee you keep.
- A read-only follower that tails the log and stays consistent with the leader.
- A `--explain` mode that says why replay stopped.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | State after any crash point equals a prefix of the acknowledged writes |
| Durability reasoning | Says where it would fsync and what that costs |
| Error handling | Mid-log corruption fails loudly and specifically |
| Tests | Truncation at every offset, delete across snapshot |
| Write-up | Notes on replication lag and what a real engine would add |

### Time box

Four to five hours, inside the four-to-six-hour estimate a third-party guide gives for the real take-home; write down what you cut.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Confirm with your recruiter whether there is a take-home and in what language; do not trust a prep site over them.
2. Learn the product's vocabulary: branching, online schema changes, sharding. Read PlanetScale's public documentation and engineering writing before the loop.
3. Handle bad input first. Database tooling that guesses is dangerous, so show that yours refuses.
4. Say what is irreversible. Distinguish a plan that is safe to retry from one that is not.
5. Write tests as if a customer's data depends on them.
6. In the write-up, discuss locks, backfills and replication lag even if you do not implement them.
7. Prepare for a deep-dive round on MySQL internals if you are applying to database roles: indexes, replication and transactions.

## What candidates report

PlanetScale has not published its interview process, and we found no firsthand candidate account of its take-home. What exists is a set of interview-prep guides that describe one. They are secondhand and partly disagree with each other, so treat the shape below as a hypothesis and confirm with your recruiter.

| | |
|---|---|
| Roles | Senior and staff engineers, per prep guides; format for other levels unknown |
| Stack | One guide says it depends on the team: Go for core and infrastructure, TypeScript for the dashboard, Python for data tooling |
| Time box | One guide estimates 4-6 hours; unconfirmed |
| Deliverable | Guides suggest a database-adjacent task such as a small query router, a sharding extension or a schema-migration tool (as reported by a third-party guide) |
| How it is graded | Guides say clean code, error handling, testing discipline and edge cases; unverified |

The guide we read in full describes a recruiter screen, a 60-minute technical phone screen with a systems-flavoured problem, a take-home described as common for senior and staff roles, then an onsite of four or five rounds: coding, system design, a database and systems deep dive on MySQL internals and Vitess, and a behavioural round. It hedges its own claims; it calls the take-home "common" or applicable to "many" roles and its task types "historically" database work. A search summary also notes the guides disagree on the number of stages and rounds. We found no PlanetScale-authored page describing any of this.

We found no firsthand public report of a PlanetScale take-home as of December 2026.

### Sources

- [PlanetScale Interview Guide 2026, techinterview.org](https://www.techinterview.org/companies/planetscale/), published 2026-04-24, read 2026-12-13: stages, take-home estimate, evaluation areas, hedged wording (third-party)
- [PlanetScale's Interview Process (2026), TechPrep](https://www.techprep.app/blog/planetscale-interview-process), undated, seen via search 2026-12-13 (snippet only): take-home mentioned for senior and staff roles, database-adjacent
- [PlanetScale software engineer interview guide, PracHub](https://prachub.com/interview-guide/planetscale-software-engineer-interview-questions-guide-2026), undated, seen via search 2026-12-13 (snippet only): another prep-site description

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/planetscale-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

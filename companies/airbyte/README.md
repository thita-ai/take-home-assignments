---
company: Airbyte
slug: airbyte
reported_format: "Take-home or a live coding call as a mid-process step (third-party guides, 2026); a support-engineer log-analysis task is described in one guide"
time_box: "not stated in any source we could read; a one-week deadline for a support-role report came from a search snippet we could not confirm"
last_reviewed: 2026-12-13
---

# Airbyte take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/airbyte](https://thita.ai/take-home-assignments/airbyte?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a tiny data connector. A fake source returns records in pages with an updated-at field. Your connector reads them incrementally, writes to a fake destination, and checkpoints state so a failed run resumes without duplicating or missing records.

### Requirements

1. Full refresh and incremental modes; incremental uses a stored cursor.
2. State is saved only after a page is written, so a crash re-reads at most one page.
3. Destination writes are idempotent by primary key.
4. Tests that inject a crash mid-run, plus `NOTES.md` on schema changes.

### Stretch goals

- Detect a new column in the source and add it to the destination.
- Handle records deleted at the source.
- Throttle to a rate limit you configure.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No loss or duplication after a crash |
| Design | Source, destination and state store separated |
| Tests | Crash injection and replay |
| Notes | Schema drift discussed |

### Time box

Four hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Reason about delivery guarantees: at-least-once with idempotent writes is a good default.
2. Save state only after a durable write.
3. Make crash tests deterministic.
4. Know the vocabulary: connector, stream, cursor, state, full refresh.
5. Use the quick-start of the open-source project to see what a real connector looks like.
6. If the role is support, practise reading logs and writing clear diagnoses.
7. Ask whether the take-home or a live coding call applies to you.

## What candidates report

Airbyte reports describe a recruiter screen, a take-home or coding call, a virtual onsite and a hiring manager step. No Airbyte page describes the take-home; the descriptions come from third-party guides.

| | |
|---|---|
| Roles | Software engineer (platform, integrations, support engineering tracks) |
| Stack | Java, Python or Kotlin for the coding phone screen (techinterview.org); unknown for the take-home |
| Time box | Not stated by the sources we could read |
| Deliverable | A take-home treated as production work: runnable code, tests, a README with assumptions (PracHub); log analysis in support-flavoured reports |
| How it is graded | Unknown |

Dataford describes a process of five rounds with the take-home as round three (we could not load the page; search result only).
techinterview.org (published 6 May 2026, updated 12 July 2026) lists a take-home or coding phone screen in Java, Python or
Kotlin, then a virtual onsite of five rounds, and does not describe the take-home itself. PracHub (updated 2 October 2026)
calls the take-home the third of five stages, links some reports to log analysis, and advises a runnable solution, tests and
a README of assumptions and trade-offs; it gives no time limit. These guides are third-party and may be partly synthesised from
candidate reports. Slow email follow-up is a common complaint.

### Sources

- [techinterview.org: Airbyte interview guide 2026](https://www.techinterview.org/companies/airbyte-interview-guide/), read 2026-12-13, published 6 May 2026, updated 12 Jul 2026: recruiter screen, take-home or coding phone screen, virtual onsite; no take-home details
- [PracHub: Airbyte software engineer interview guide 2026](https://prachub.com/interview-guide/airbyte-software-engineer-interview-questions-guide-2026), read 2026-12-13, updated 2 Oct 2026: take-home as round three of five, log analysis, no time limit stated
- [Dataford: Airbyte software engineer](https://dataford.io/interview-guides/airbyte/software-engineer), read 2026-12-13 (page did not load; search result only; undated): five rounds with take-home as round three
- [Glassdoor interview reviews for Airbyte, software engineer, seen via search, Feb 2025](https://www.glassdoor.ca/Interview/Airbyte-Interview-Questions-E2428082.htm), read 2026-12-13 (listing page; individual review not opened): recruiter screen, take-home, hiring manager, onsite

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/airbyte-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

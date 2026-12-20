---
company: Dream11
slug: dream11
reported_format: "No public take-home report found; engineering loops are reported to include a machine coding (low-level design) round"
time_box: unknown
last_reviewed: 2026-12-13
---

# Dream11 take-home assignment

## Practice assignment

*No public take-home has been reported for Dream11; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/dream11](https://thita.ai/take-home-assignments/dream11?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Model a fantasy cricket contest. A user picks 11 players from a pool under a credit budget with role limits; players
earn points from match events; contests rank users. Build the domain model, team validation and a leaderboard.

### Requirements

1. Team validation: exactly 11 players, budget, minimum and maximum per role, no duplicates.
2. Scoring: points per event type from a table you define; a captain earns double.
3. Leaderboard with tie handling you choose and document.
4. Tests, and `NOTES.md` on how events would stream in during a live match.

### Stretch goals

- Recompute rankings incrementally per event rather than from scratch.
- Contest lifecycle: open, locked at start time, settled.
- Sketch the schema and the read path for many concurrent viewers (describe the shape, not made-up numbers).

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Design | Clear entities, patterns used where they earn their place |
| Correctness | Validation edge cases, tie-breaking |
| Tests | Behaviour-driven and readable |
| Notes | Live-data thinking |

### Time box

Three hours, in the spirit of a machine coding round.

### How to submit to yourself

No starter is provided for this company. Create `solution/` with `tests/` and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Spend ten minutes on the entity design before typing code; reports say architecture is discussed first.
2. Keep classes small and testable.
3. Name your tie-break rule and defend it.
4. Show how a new scoring rule would be added without editing old code.
5. Practise timed machine coding: working code, running, in one sitting.
6. Prepare a high-level design story for spiky traffic around match start.
7. Be honest in your notes about what is simplified.

## What candidates report

We found no public report of a take-home for Dream11 engineers as of December 2026. Candidates instead describe a
machine coding round (design and implement a working system in a time-boxed session). The closest mentions are on AmbitionBox
(page updated 15 June 2026): one reviewer of unstated role complains of "no structured feedback on assignment", and an
October 2024 senior software engineer review lists a "Case Study" round that it describes as system design. Neither
says what the assignment was, so we cannot call it a take-home.

| | |
|---|---|
| Roles | SDE-2, SSE and senior software engineer reports |
| Stack | Unknown |
| Time box | Unknown |
| Deliverable | A working design in a machine coding round, with architecture discussed first |
| How it is graded | Reported topics: object-oriented design, design patterns, clean code, testable implementation |

Reports also mention a dry-run coding round, a high-level design round and long processes, one ending in a mutual
rejection after about a month.

### Sources

- [LeetCode Discuss: Dream11 interview experiences (SSE; SDE-2 2024, offer; SDE-2 Mumbai, not selected)](https://leetcode.com/discuss/interview-experience?query=dream11), read 2026-12-13 (search snippets only; the posts returned HTTP 403 to us; one is titled 2024, the others are undated): machine coding and low-level design rounds, a message broker problem
- [Glassdoor interview reviews for Dream11, software engineer, seen via search, December 2026](https://www.glassdoor.com/Interview/Dream11-Interview-Questions-E493359.htm), read 2026-12-13 (listing page; we could not open reviews and the review dates were not visible): machine coding, resume discussion and a high-level design round
- [AmbitionBox: Dream11 interview questions, page updated 15 June 2026](https://www.ambitionbox.com/interviews/dream11-interview-questions), read 2026-12-13 (page loaded): an October 2024 senior engineer review with a "Case Study" round (system design), and an undated advice line about an unspecified assignment

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/dream11-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

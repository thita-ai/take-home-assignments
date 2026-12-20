---
company: Codeium
slug: codeium
reported_format: "Algorithm-style online or take-home assessment for software engineers; one Blind post describes a roughly two-hour Python file-replication task"
time_box: "About 2 hours in one report; unknown otherwise"
last_reviewed: 2026-12-13
---

# Codeium (Windsurf) take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/codeium](https://thita.ai/take-home-assignments/codeium?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A code-search tool indexes a repository. Files import other files. When a file changes, every file that depends on it, directly or indirectly, must be
re-indexed, and a file must be indexed after the files it imports. You get a list of `(file, imported_file)` pairs and a set of changed files.
Return the files to re-index, in an order that never indexes a file before its dependencies.

Example (invented): edges `a -> b`, `b -> c`, `d -> c` mean a imports b, b imports c, d imports c. If `c` changes, re-index `c`, then `b` and `d` (either order), then `a`.

### Requirements

1. Return the affected files in dependency order. State what you do when the imports contain a cycle, and test it.
2. Run in time proportional to the size of the affected part of the graph, plus the cost of building the reverse graph.
3. Python 3, standard library only, with unit tests covering: no changes, one change, a diamond, two disconnected components, a cycle.
4. A short note explaining your choice between traversal strategies.

### Stretch goals

- Add `watch(changes_stream)` that batches changes within a window and returns one plan per batch.
- Keep a persistent cache of the reverse graph and update it incrementally when an import is added or removed.
- Explain how you would split the graph across several workers.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Order is valid; cycles are reported, not looped on |
| Complexity | Reverse graph built once; no repeated full scans |
| Testing | Shapes that break naive solutions: diamonds and cycles |
| Clarity | Long problem statement restated in your own words at the top |
| Communication | A note that names trade-offs |

### Time box

Two hours, matching the one reported limit.

### How to submit to yourself

Write the tests first, run them, then write the solution. Check that a deliberately wrong approach (a plain depth-first order without a visited set) fails at least one test.

## How to stand out

1. Restate the problem in two sentences before coding; reports mention long, awkward statements.
2. Draw the graph on a sheet and trace the sample by hand.
3. Handle cycles on purpose and say how.
4. If tools including AI are allowed, say in the README how you used them and what you checked by hand.
5. Explain complexity in terms of the affected subgraph, not the whole repository.
6. For a file-replication style task, think about partial failure: what happens if a copy stops halfway?
7. Keep the Python idiomatic: collections, generators, small functions.

## What candidates report

Codeium, the AI coding-assistant company, now trades as Windsurf in review sites. The reports below are anonymous, from 2024 and 2025 (the only one we could read in full is a Blind post of 30-31 May 2024),
and thin. One source says the process may have changed since the company was acquired. We found no official description. Codium (a different company)
also turns up in searches; we excluded it.

| | |
|---|---|
| Roles | Software engineer (most reports); a go-to-market role has a different, pitch-deck exercise |
| Stack | Python was suggested by one candidate; one Blind post describes Python files |
| Time box | 2 hours for the first assessment in one Blind post (May 2024); unknown elsewhere |
| Deliverable | Solve a graph-style problem with a long statement; or write real-time file replication methods in Python |
| How it is graded | Unknown. One report says AI tools were allowed in an online assessment |

**What recurs.** An assessment that resembles a standard online coding test rather than a long project, with a medium-level problem and a wordy statement,
followed by a loop that one candidate called fairly easy next to it. One candidate suggested preparing with Python assignments and reading about distributed
functions.

**What is a single report.** The file-replication task with a two-hour limit, and the "2 take home OAs" description, come from one Blind post dated May 2024, from a candidate who declined to continue. The statement that AI tools were allowed comes from one
review. The go-to-market pitch-deck exercise is a different role entirely.

### Sources

- [Blind: "Take home coding assessments?", posted 30 May 2024, reply 31 May 2024](https://www.teamblind.com/post/take-home-coding-assessments-d6lfkuyx), read 2026-12-13 (page loaded): a recruiter described the Codeium process as "2 take home OAs"; the first was 2 hours; in the reply the poster describes Python work with 5 source files and methods for real-time file replication. The poster declined further interviews
- [Glassdoor interview listing for Codeium / Windsurf, Glassdoor](https://www.glassdoor.com/Interview/Codeium-Interview-Questions-E9783376.htm), seen via search 2026-12-13 (listing pages did not load for us, so individual review dates are unconfirmed): software engineer reviewers describe a graph-style problem with a complicated statement and, in one, an assessment where any tool including AI was allowed; a go-to-market review describes a pitch-deck exercise for a non-engineering role
- Taro (Jointaro) Windsurf software engineer interview experiences, Mountain View, January 2025, seen via search 2026-12-13 ([listing](https://www.jointaro.com/interviews/companies/windsurf/), page did not load for us, rate-limited): candidate account of the loop, not read in full

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/codeium-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

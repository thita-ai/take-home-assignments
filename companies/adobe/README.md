---
company: Adobe
slug: adobe
reported_format: "Team-dependent take-home after the recruiter or manager call (a small project, reviewed in a later round); the standard flow is an online assessment and team interviews"
time_box: "2 to 4 hours of work inside a 3 to 7 day window (one guide); one review mentions a 4-hour test"
last_reviewed: 2026-12-13
---

# Adobe take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/adobe](https://thita.ai/take-home-assignments/adobe?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Implement the core of an undo and redo history for a simple document editor, as a library with tests. A document is a list of text lines. Operations are insert line, delete line and replace line. Build the history with a command pattern or deltas, whichever you can defend. Use any language, in about three hours.

### Requirements

1. `apply(op)`, `undo()` and `redo()`; redo history is discarded when a new operation is applied after an undo.
2. Undo of a delete restores the line at its original position.
3. Operations can be grouped into a transaction that undoes as one step.
4. Bound the memory: a configurable maximum number of history entries, dropping the oldest.
5. README: your choice of commands or snapshots, the memory trade-off, and one case where your design is awkward.

### Stretch goals

- Coalesce consecutive replaces on the same line into one history step.
- Add `save_point()` and `is_dirty()`.
- Make history serialisable and write a round-trip test.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Undo and redo are exact inverses on every operation |
| Design | Clear command or delta abstraction; no copying the whole document per step without justification |
| Tests | Randomised sequences compare against snapshot oracle |
| Communication | Trade-off between memory and complexity stated |

### Time box

Three hours; within the 2 to 4 hours one guide reports.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- apply, undo, redo, undo: document equals the state after the first undo;
- apply after undo discards the redo stack;
- a grouped transaction undoes in one step;
- a randomised test applies 500 random operations and undoes all of them back to the start;
- the history limit drops the oldest entry without corrupting newer ones.

## How to stand out

1. Ask whether your team uses a take-home. A guide says it depends on the product team, and the standard flow has none.
2. Write production-style code: descriptive names, small functions, comments on non-obvious logic. A guide lists these as what is checked.
3. Handle edge cases and errors explicitly. The same guide says tidy code with a missed edge is forgiven more than messy code.
4. Plan for the walk-through round. One report says you may walk through and extend your solution, so keep the design easy to extend.
5. Write a randomised test against a simple oracle, here a full snapshot.
6. Keep the README short and honest, with a trade-offs paragraph.
7. Respect the time box even if the window is several days.

## What candidates report

Adobe's own process page lists a recruiter conversation, a hiring manager interview, skills assessments and team interviews. Some candidates and guides report a take-home on certain teams, for example a REST endpoint.

| | |
|---|---|
| Roles | Software engineer reports across product teams |
| Stack | Varies; a REST API server example is mentioned |
| Time box | 2 to 4 hours of work with a 3 to 7 day window (one guide); 4 hours in one review |
| Deliverable | A project you later walk through and may extend in a virtual onsite round (guide) |
| How it is graded | Production-quality code, clear functions, edge cases and error handling according to one guide |

**What recurs.** A guide and several reviews say the take-home is not a standard step and depends on the product team. Where present, it comes after the recruiter screen or hiring manager interview, separate from the online assessment, and a later round is spent walking through your solution.

**What is one report.** A Glassdoor reviewer was asked to set up a simple server with a RESTful endpoint; another was given a test to finish in four hours during working hours. A guide says messy or buggy take-home code can derail the follow-up round while missed edge cases in well-structured code are forgiven.

### Sources

- [Adobe interview process and questions (interviewing.io)](https://interviewing.io/adobe-interview-questions), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): process outline and optional take-home
- [Glassdoor interview reviews for Adobe](https://www.glassdoor.com/Interview/Adobe-Interview-E1090.htm), seen via search snippets 2026-12-13, individual reviews undated: a take-home task and time
- [Adobe software engineer interview (DataInterview)](https://www.datainterview.com/blog/adobe-software-engineer-interview), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): guide describing take-home expectations and walk-through round

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/adobe-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

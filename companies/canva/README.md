---
company: Canva
slug: canva
reported_format: "Official: a live AI-assisted coding interview in which candidates use their own AI tools on a realistic, ambiguous product problem; reviews also mention unassisted coding, system design and behavioural rounds"
time_box: "Not stated by Canva; Glassdoor reports vary"
last_reviewed: 2026-12-13
---

# Canva take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/canva](https://thita.ai/take-home-assignments/canva?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the core of a design canvas. A page holds rectangles and text boxes, each with a position, size and layer. Users can add, move, resize, delete and reorder elements. Every action can be undone and redone. When an element is dragged, it snaps to the page edges and to the edges and centres of other elements if within a threshold.

### Requirements

1. A `Canvas` model with `add`, `move`, `resize`, `delete`, `bring_forward`, `send_backward`. Elements have stable ids.
2. Undo and redo with a bounded history; a new action after an undo clears the redo stack.
3. `snap(element_id, proposed_x, proposed_y, threshold)` returns the snapped position and which guides matched.
4. `hit_test(x, y)` returns the topmost element at a point.
5. `to_json()` and `from_json()` round-trip, with a version field and a clear error for unknown versions.
6. Tests for each operation, including undo after delete and snapping to two targets at once.

### Stretch goals

- Grouping: move a group as one undoable action.
- Multi-select with an alignment command (left, centre, distribute evenly).
- Operation log suitable for two clients to merge, with a short note on conflicts.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Problem breakdown | Starts from clarifying questions and a written plan |
| Model design | Commands are small, reversible and testable |
| AI use | Output is read, tested and corrected, not pasted in bulk |
| Production habits | Validation, versioned JSON, clear errors, tidy commits |
| Discussion | Can say what would change at scale or with collaboration |

### Time box

Three hours, then twenty minutes to talk through it out loud as if to an interviewer.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Practise with the AI tools you plan to use, in the editor you plan to use, before the day. Canva tells candidates to.
2. Spend the first minutes clarifying scope and sketching the design, then let the tool write routine code.
3. Say your own thinking aloud before asking the tool, as the interviewer guide suggests.
4. Read and run everything the tool writes. Be ready to point at a bug in it.
5. Resist the feature marathon: finish one slice with tests before starting the next.
6. Leave five minutes to explain trade-offs, what production would need and how it scales.
7. Do not show off prompting tricks; Canva names that as a weak pattern.

## What candidates report

Canva is the unusual case where the company itself has written about its coding interview, and it is not a take-home. It is a live exercise in which you are expected to use AI tools. This page reports what Canva says in two engineering-blog posts, notes what reviewers add, and offers an original practice task shaped like a design editor.

| | |
|---|---|
| Roles | Backend and frontend engineering (Canva blog); machine learning candidates are also expected to use AI tools |
| Stack | Whatever AI tools and language you prefer; Canva names Copilot, Cursor and Claude as examples |
| Time box | The posts do not give a duration |
| Deliverable | A working solution built live, then a discussion of it |
| How it is graded | Canva lists the signals below |

Canva says it piloted an "AI-assisted coding" competency in place of its computer-science fundamentals screen for backend and frontend roles. Candidates are told in advance, expected to bring preferred AI tools, and given a complex, ambiguous, product-like problem that cannot be solved with one prompt. Its example is a control system for aircraft takeoffs and landings at a busy airport. A second post, written for interviewers, says candidates use an AI-integrated development environment with a basic project set up beforehand, and that they should be able to discuss what they built, why, what they would improve and how it would scale.

The assessed signals, as Canva states them: breaking down ambiguity and asking clarifying questions, sound technical decisions with AI as an aid, finding and fixing faults in AI-generated code, and meeting production standards. The weak patterns it names are the "AI showcase", the "feature marathon" and the "hands-off" candidate. Glassdoor reviews from 2025 and 2026 describe a mix of recruiter screen, coding rounds with and without AI, system design and behavioural rounds. We found no public report of a take-home project.

### Sources

Note: Glassdoor returned HTTP 403, so Glassdoor claims come from search snippets we could not open in full. We do not link individual reviews because we could not confirm which one holds which claim; Glassdoor is cited as interview listings, seen via search in December 2026. Review dates are given where a snippet showed one and are otherwise undated.

- [Yes, you can use AI in our interviews, Canva Engineering Blog](https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews), published 2025-06-11, read 2026-12-13: the AI-assisted coding competency, the assessed signals, preparation advice
- [AI interview success, Canva Engineering Blog](https://www.canva.dev/blog/engineering/ai-interview-success/), published 2025-10-20, read 2026-12-13: environment, what candidates do well and badly, closing discussion
- [Glassdoor listing: Canva interview review, Glassdoor](https://www.glassdoor.co.in/Interview/Canva-Interview-Questions-E1013251.htm), review date not shown in the snippet, seen via search 2026-12-13 (snippet only; page returned 403): mix of coding and design rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/canva-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

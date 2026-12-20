---
company: Notion
slug: notion
reported_format: "Product-flavoured take-home (a homepage recreation in one report, an extensive project plus panel demo in another); an intern exercise using Notion's API is described on the company's own page, which we could not load"
time_box: "about one week for the homepage task (2024 report); 2-3 hours for interns (official page, search snippet only); 5-8 hours for senior roles per a third-party guide"
last_reviewed: 2026-12-13
---

# Notion take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/notion](https://thita.ai/take-home-assignments/notion?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/blocks.py` models a page as a tree of blocks (headings, text, to-dos) and renders it to Markdown. Add the
operations an editor needs: move a block between parents, and undo.

### Requirements

1. `move(root, block_id, new_parent_id, index)` relocates a block and its subtree.
2. Reject moves into the block's own descendants and moves of the root; leave the tree untouched on failure.
3. Add an undo stack that reverses moves.
4. Tests for each rule, and `NOTES.md` on the data structure choices.

### Stretch goals

- Render nested to-dos with a progress line ("2 of 3 done") per parent.
- Serialise to JSON and back, preserving order.
- Sketch (in notes) how two users moving blocks at once could conflict, and one way to resolve it.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Tree invariants after every operation: single parent, no cycles |
| Design | Operations as data so undo is straightforward |
| Tests | Failure paths leave the tree unchanged |
| Product sense | Notes mention what a user would feel on a bad move |

### Time box

Three hours.

### How to submit to yourself

```
cd companies/notion/starter
make test
STRETCH=1 make test
```

## How to stand out

## How to stand out

1. Study the product before building. The frontend candidate said expectations about design decisions differed between stages.
2. Treat blocks as the core model; do not hardcode a "page" special case.
3. Make failures atomic: a rejected move changes nothing.
4. Expect to be asked to defend or extend your code; keep functions small.
5. Write the user-visible behaviour in your notes, not only the data structure.
6. If the exercise uses an API, read its docs fully and handle rate limits and pagination.
7. Submit with a short run guide and a note on what you cut.

## What candidates report

Notion's own intern recruiting page is reported to describe a language-agnostic exercise using its API, estimated at two to
three hours, but that page did not load for us, so we only know it from a search snippet. Candidate write-ups from 2024
describe a homepage recreation and a larger project with a panel demo. Details for senior roles come from a third-party
guide and are weaker.

| | |
|---|---|
| Roles | Software engineer interns (official page, snippet only), software engineer (2024 report), solutions engineer (2024 report) |
| Stack | Language-agnostic for interns (snippet); recreating Notion's homepage as a frontend task in one report |
| Time box | 2-3 hours for interns (snippet only); about one week for the homepage task; 5-8 hours for senior roles per a third-party guide |
| Deliverable | Working code, then a review call; the solutions engineer report ended with a panel demo |
| How it is graded | Unknown officially; the frontend candidate felt expectations about design decisions differed between the take-home and the technical round |

The frontend candidate (interviewed May 2024) was rejected after the technical round and put it down to mismatched
expectations about design decisions. The solutions engineer (interviewed April 2024) calls the take-home extensive but does
not say how long it took or what it asked. The third-party guide says the take-home is used for many senior and staff
roles, historically a collaborative editor, a block-based data model or sync logic, with code quality and a design
document weighted heavily. That is a guide's claim, not a candidate report or a Notion statement.

### Sources

- [Notion careers: SWE Intern Winter/Summer 2025 process page](https://notion.notion.site/SWE-Intern-Winter-Summer-2025-8e4b4fe36f6144229acc685b06b5bd26), read 2026-12-13 (page did not render when fetched; the intern take-home using Notion's API at 2-3 hours is from a search snippet; page undated, titled for 2025 interns)
- [PracHub: Notion software engineer interview with a homepage assignment](https://prachub.com/interview-experiences/notion-software-engineer-interview-with-a-homepage-assignment-and-react-questions-28688), read 2026-12-13 (page loaded; posted 2026-12-03, interview May 2024): recreate Notion's homepage, about one week, rejected after the technical round
- [PracHub: Notion Labs solutions engineer take-home and panel demo](https://prachub.com/interview-experiences/notion-labs-solutions-engineer-interview-with-a-take-home-project-and-panel-demo-1e7a2b3260), read 2026-12-13 (page loaded; posted 2026-09-17, interview April 2024): extensive take-home, panel demo, no time stated
- [techinterview.org: Notion interview guide](https://www.techinterview.org/companies/notion/), read 2026-12-13 (page loaded; dated 2026-04-23, updated 2026-07-12; third-party): 5-8 hour take-home for many senior and staff roles

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/notion-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

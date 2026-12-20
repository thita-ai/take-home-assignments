---
company: Figma
slug: figma
reported_format: "Reports disagree: a 3 to 5 hour take-home for frontend and some infrastructure roles in some guides; others say Figma prefers live collaborative sessions"
time_box: "3 to 5 hours or a few days (guides); none stated by Figma"
last_reviewed: 2026-12-13
---

# Figma take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/figma](https://thita.ai/take-home-assignments/figma?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small versioned configuration store with branches and a three-way merge. A config is a flat map of string keys to string values. You can `commit(branch, changes)` where changes set or delete keys, create a branch from another branch's head, and `merge(source, target)`. Merge compares both heads against their nearest common ancestor and combines the changes, reporting conflicts instead of guessing. Use any language; TypeScript or Python both suit.

### Requirements

1. Commits are immutable and have an id and a parent; branches are names that point at a commit.
2. `merge` finds the nearest common ancestor and applies three-way rules per key: a change on one side wins, an identical change on both sides is fine, different changes to the same key are a conflict.
3. A merge with conflicts changes nothing and returns the list of conflicting keys with the base, source and target values.
4. A delete on one side and an edit to the same key on the other is a conflict, not a silent win.
5. README: your merge rules, one case where users may be surprised, and what you would add for merging nested values.

### Stretch goals

- Let the caller pass a resolution map for conflicts and complete the merge.
- Handle criss-cross histories where two common ancestors exist, and explain your choice.
- Add `revert(commit)` that creates a new commit undoing one earlier commit.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Merge results match the three-way rules; a failed merge leaves state untouched |
| Design | Small, explicit rules; history as immutable data |
| Tests | Ancestor finding, both-sides-same-change, delete versus edit, repeated merges |
| Communication | Honest about surprising cases and scope |

### Time box

Four hours, the middle of the 3 to 5 hour figure one guide reports (a single, unconfirmed source).

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- merging a branch into itself or into an ancestor changes nothing;
- the same change on both sides is not a conflict;
- delete on one side and edit on the other reports the key as a conflict;
- a conflicted merge leaves both branch heads unchanged.

## How to stand out

1. Ask the recruiter whether the loop has a take-home or collaborative live sessions. Sources disagree, so confirm.
2. If a frontend task, build for interaction quality: keyboard use, focus, sensible empty states and performance on larger inputs.
3. State the data model first. For editor-like problems, the model decides everything else.
4. Test undo, redo or merge properties with randomised sequences, not a few hand-written cases.
5. Be explicit about anomalies and trade-offs; a reviewer working on collaborative software will ask.
6. Write a README that lets someone run the demo in one command.
7. Prepare for a jam-style session in addition, where you build or debug with an interviewer.

## What candidates report

Secondary sources disagree about Figma's take-home. Some guides describe a 3 to 5 hour small-feature exercise for frontend and some infrastructure roles, one says a few days, and another says Figma avoids take-homes in favour of collaborative sessions.

| | |
|---|---|
| Roles | Frontend and some infrastructure roles (guides); Figma software engineers generally |
| Stack | Browser and TypeScript-style work for frontend; unknown otherwise |
| Time box | 3 to 5 hours (one guide), a few days to return it (another); none from Figma |
| Deliverable | A small feature or interactive component |
| How it is graded | Not published; guides say problem solving and, in a collaborative editor context, data model reasoning |

**What conflicts.** An interview guide says the take-home is a three to five hour exercise that implements a small feature for frontend and some infrastructure roles, historically variations such as a mini collaborative editor or undo and redo for a data model. Another guide says the assignment varies by role and typically comes after the hiring manager interview with a few days to complete. An article says many Figma roles skip take-homes in favour of collaborative sessions that mimic real work.

**What we could not verify.** Any official Figma page. The task examples come from a single prep guide and we cannot confirm them.

### Sources

- [Figma interview guide 2026 (TechInterview)](https://www.techinterview.org/companies/figma/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): 3 to 5 hour take-home and example tasks
- [Figma interview process (Final Round AI)](https://www.finalroundai.com/blog/figma-interview-process), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): assignment after hiring manager interview, few days
- [How Figma hires (Paraform)](https://www.paraform.com/blog/how-figma-s-hiring-strategy-reinforces-their-culture-and-product), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): claim that many roles use collaborative sessions instead
- [Figma software engineer interview (Exponent)](https://www.tryexponent.com/guides/figma-software-engineer-interview), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): stage list including a coding assignment

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/figma-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

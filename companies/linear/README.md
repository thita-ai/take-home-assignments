---
company: Linear
slug: linear
reported_format: "Official (December 2023 post): a paid work trial of 2 to 5 days as a final stage; third-party guides (April and May 2026, unsourced) also claim a 4 to 8 hour take-home"
time_box: "work trial 2 to 5 days (official); take-home 4 to 8 hours (single third-party claim)"
last_reviewed: 2026-12-13
---

# Linear take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/linear](https://thita.ai/take-home-assignments/linear?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small chores board for a shared flat. Chores repeat on a schedule (daily, weekly on given days), members claim a chore for a date, can swap a claimed chore with another member, and mark it done or skipped. The board keeps a history of every change and shows what changed since a member last looked. Choose any stack you like, and keep the UI optional: a well-designed command-line or library API counts, if you explain it.

### Requirements

1. State transitions (open, claimed, done, skipped) are explicit and recorded with a timestamp and actor.
2. A swap between two members is atomic: both claims change or neither does, and the history shows one swap event.
3. A "what changed since I last looked" view that does not require rereading everything.
4. A check-in note after the first hour and a short presentation note at the end: what you built, what you cut, what you would do next.
5. A `NOTES.md` on how you would make the board work offline on phones and sync later.

### Stretch goals

- Keyboard-driven operation of every action.
- Undo for the last change.
- An optimistic local update model with conflict handling when two members claim the same chore at once.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Product sense | The workflow fits how a household really shares chores; defaults are sensible |
| Ownership | You made decisions and recorded them |
| Quality | Small, tested, polished core |
| Communication | Check-in and final note are crisp |

### Time box

Choose one: a 6-hour version (the figure is practice pacing, not a published limit; the unsourced guides say 4 to 8 hours), or a two-day version if you want to practise the longer work trial rhythm described in Linear's post. Write your plan first.

### How to submit to yourself

Present it to a friend in five minutes as a final presentation, then ask them to vote independently: strong yes, or anything else.

## How to stand out

1. Treat it as a work trial: collaborate, check in, and present.
2. Ship a small polished thing rather than a wide rough one.
3. Make product decisions out loud and record them.
4. Pay attention to speed and keyboard flow; Linear is known for them.
5. Ask questions during kickoff; collaboration is evaluated.
6. Know that the bar is a strong yes, so aim for a standout, not adequate.
7. Confirm payment terms and daily rate in writing before you start.

## What candidates report

Linear, the issue-tracking company (linear.app), says in its own blog, in a post dated 13 December 2023, that it uses a paid work trial as a final stage, for all roles. That is the best-sourced fact here, but it is more than two years old. A third-party site also claims a four-to-eight-hour take-home in two 2026 guides, which cite no source and which we could not corroborate.

| | |
|---|---|
| Roles | All roles use the work trial, per Linear; the take-home claim concerns engineering |
| Stack | TypeScript, per a third-party guide; Linear says the project is real work the team plans to ship |
| Time box | Work trial of 2 to 5 days, senior roles usually the full 5, paid at a daily rate stated up front; take-home claim 4 to 8 hours |
| Deliverable | A real project, with a kickoff, a candidate-led check-in and a final presentation |
| How it is graded | Evaluators vote independently; anything short of a strong yes is a no; they look at collaboration, problem solving, ownership and product sense |

The Linear blog gives an example: an engineer building a feature for triaging feature requests. The third-party techinterview.org guide, which cites nothing and says "historically", describes a 60-minute TypeScript phone screen, a take-home of a small feature end to end (data model, client, sync) or extending a starter app, then a three-to-five round onsite. The same site's frontend guide (4 May 2026, which we read) says most candidates get a frontend project of 4 to 8 hours, graded on naming, file organisation, accessibility, performance and polish, with a review interview afterwards; it cites no source either.

### Sources

- [Why and how we do work trials at Linear](https://linear.app/blog/why-and-how-we-do-work-trials-at-linear), read 2026-12-13, published 13 December 2023: paid 2 to 5 day work trial for every role, senior roles usually 5 days, daily rate stated up front, example engineer project (a feature for triaging feature requests), evaluators vote independently and anything other than a strong yes is a no; the post mentions no take-home
- [Linear interview guide 2026 (techinterview.org)](https://www.techinterview.org/companies/linear/), read 2026-12-13, published 24 April 2026, updated 3 July 2026: says the take-home "runs 4-8 hours" and "historically" involved a small end-to-end feature or extending a starter app; it cites no source for the take-home or the stage list
- [Linear frontend engineering interview guide 2026 (techinterview.org)](https://www.techinterview.org/post/3233474955/linear-frontend-engineering-interview-2026/), read 2026-12-13, published 4 May 2026, updated 30 June 2026: says most candidates get a frontend project of 4 to 8 hours, graded on naming, file organisation, accessibility, performance and polish, followed by a take-home review interview; its only cited source is itself, so treat it as unverified

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/linear-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

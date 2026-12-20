---
company: Ashby
slug: ashby
reported_format: "Official pages (last updated Nov 2020 and Feb 2022, so possibly stale): engineer technical challenge (take-home or live), React component API design (take-home or live), past-project deep dive"
time_box: "About 90 minutes of work plus a 30-minute discussion for the component API take-home; the engineer technical challenge is listed as a 2-hour take-home"
last_reviewed: 2026-12-13
---

# Ashby take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/ashby](https://thita.ai/take-home-assignments/ashby?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/pipeline.py` models applications moving through hiring stages (applied, screen, interview, offer, hired) with a history of
each move. Extend it into something a recruiting team could trust, and write a two-page design note that says why.

### Requirements

1. Keep the existing behaviour: stages are taken in order, duplicates are rejected, counts per stage are correct.
2. Add `reject(app_id, reason, at)`, which is allowed from any open stage and is terminal.
3. Write `DESIGN.md` (two pages at most): the data model, the rules you chose, the questions you would ask a product manager, and the one thing you chose not to build.

### Stretch goals

- `undo(app_id)` that reverses the last move and its history entry.
- Require interview feedback before an application can reach the offer stage (`STRETCH=1 make test`).
- Sketch, in prose, how this would be exposed to a React front end and which fields the UI must never infer.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Illegal moves fail loudly; history stays consistent after undo and reject |
| Design | Rules live in one place; adding a stage means editing one list |
| Tests | One test per rule, plus a regression test per bug you hit |
| Communication | A short note that leads with decisions and states assumptions |

### Time box

Two hours. The design note is graded as much as the code.

### How to submit to yourself

```
cd companies/ashby/starter
make test
STRETCH=1 make test
```

Then re-read `DESIGN.md` and delete every sentence that does not support a decision.

## How to stand out

1. Lead the document with your recommendation, then the reasoning. Ashby's own page asks for brevity and core requirements first.
2. List your assumptions explicitly. The official rubric rewards stating them.
3. Pick a design and defend it; do not present three options and refuse to choose.
4. Name the trade-off between flexibility for front-end engineers and simplicity for full-stack engineers if your task involves an API.
5. Include accessibility (keyboard, screen reader behaviour) even when the prompt does not push you to.
6. Prepare a past project you can explain in plain language. The deep-dive page says communication is a key assessed skill.
7. If you pick the live option, practise talking while writing in a markdown editor.

## What candidates report

Ashby, the recruiting software company, publishes how it assesses engineers. That makes this one of the better-documented
take-homes, but the official pages are old: the React component page says it was last updated 20 November 2020, and a search summary
dates the engineer technical challenge page 1 February 2022. Confidence is therefore medium, not high: the format may have changed. The
emphasis is on written design, not on a coding contest.

| | |
|---|---|
| Roles | Software engineers (official pages); UX and design roles have their own challenge |
| Stack | React for the component API challenge (official); otherwise unspecified |
| Time box | About 90 minutes plus a 30-minute discussion for the component API take-home, due within a week of starting (official page, last updated 2020-11-20); 2 hours listed for the engineer technical challenge (official page, last updated 2022-02-01 per a search summary) |
| Deliverable | A written document viewable in a browser: for the component task, a pseudo-JSX API with props, example usage, trade-offs and accessibility notes |
| How it is graded | Handling ambiguity, balancing flexibility against simplicity, covering every requirement and stating assumptions, clear reasoning, brevity (official) |

**What is official.** Ashby's own resources page says candidates can do the component API challenge as a live 75-minute
session in a shared editor or as a take-home document. The task is to design the API for a family of dropdown and autocomplete
components that must support several trigger and popover variations. It asks for components, props, example usage, libraries
you drew on, trade-offs and accessibility. The graders want a succinct write-up, roughly two pages, covering the core requirements first.
The engineer technical challenge page is described in search results as a take-home (about 2 hours, questions to Ashby included) or live exercise in which the
candidate acts as product manager and technical designer, simulating a project up to implementation, with a written artifact as the output; the summary dated it
1 February 2022. When we fetched it directly on 2026-12-13 the page returned a 404, so we rely on the search summary.

**What is anecdotal.** A Glassdoor review from around February 2022 (seen via search) describes an interview process; we could not confirm which take-home it refers to. It is one account and dated.

### Sources

- [Ashby: Design an API for a React Component challenge](https://www.ashbyhq.com/resources/react-component-api-challenge), page says last updated 2020-11-20, read 2026-12-13 (page loaded): live 75-minute or take-home (about 1.5 hours plus a 30-minute discussion, return within a week), deliverable and grading points
- [Ashby: Engineer Technical Challenge](https://www.ashbyhq.com/resources/engineer-technical-challenge), last updated 2022-02-01 per a search summary, read 2026-12-13 (direct fetch returned 404; search summary only): about 2 hours, written plan before implementation
- [Ashby: UX Technical Challenge](https://www.ashbyhq.com/resources/ux-technical-challenge), undated, read 2026-12-13 (search summary only): take-home or live option, design roles only
- [Ashby: Engineer Past Projects Deep Dive](https://www.ashbyhq.com/resources/engineer-past-projects-deep-dive), undated, read 2026-12-13 (search summary only): communication is a key assessed skill
- [Glassdoor interview reviews for Ashby](https://www.glassdoor.com/Interview/Ashby-Interview-Questions-E6016688.htm), seen via search, 2022 reviews, read 2026-12-13 (review pages not fetched): a screen followed by a take-home

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/ashby-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

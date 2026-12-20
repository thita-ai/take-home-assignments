---
company: DoorDash
slug: doordash
reported_format: "Take-home project (REST web app with tests) in some older Glassdoor reviews; the current loop described by a 2026 guide has no take-home"
time_box: "unknown; one report says it took a full weekend, another says about two days to return it"
last_reviewed: 2026-12-13
---

# DoorDash take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/doordash](https://thita.ai/take-home-assignments/doordash?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/dispatch.py` assigns waiting orders to couriers on a grid. Each courier can hold one order. The baseline gives
each order, oldest first, the first free courier in the list, which is valid but ignores where anyone is. Make the
dispatcher sensible, then wrap it in a small HTTP-free "API layer" of your own design (plain functions that validate
input and return JSON-ready dicts), so a REST handler could call it.

### Requirements

1. No courier is assigned twice, and every order that can be served is served.
2. Reject bad input (missing ids, duplicate ids, non-numeric coordinates) with a clear error, not a crash.
3. Add tests for the cases you handle. Do not edit the provided validity tests.
4. A short `NOTES.md`: your assignment rule, its complexity, and one case where it gives a poor answer.

### Stretch goals

- Prefer the nearest courier (`STRETCH=1 make test`), then handle the case where a greedy choice for an old order
  starves a nearby later one.
- Compare greedy with an optimal matching on small inputs and say how far off greedy gets.
- Add a "reassign" operation for when a courier goes offline mid-delivery.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Invariants hold on random inputs, including more orders than couriers and the reverse |
| Design | Dispatch rule separated from input validation and from the layer that shapes responses |
| Tests | Edge cases first (empty, ties, one courier), then random worlds |
| Notes | Honest about where greedy fails and what you would measure in production |

### Time box

Four hours is plenty. Reports suggest candidates overspend; stop and write notes at the limit.

### How to submit to yourself

```
cd companies/doordash/starter
make test                 # baseline passes
STRETCH=1 make test       # fails until the dispatcher uses distance
```

## How to stand out

1. Put the matching rule behind one small function and keep validation and response shaping outside it. Reviewers in
   reports mention abstraction.
2. Write tests before the rule, and show the commit order. One report lists test-driven development as a signal.
3. Name the HTTP verbs and status codes you would use for each operation, even if you do not run a server.
4. Leave the code easy to extend. A reported later round asks you to add to your own project.
5. Say what you would measure in a real marketplace: wait time, courier idle time, cancellations.
6. Keep a short README with how to run it. Reviewers who cannot run your code cannot grade it.
7. Mind the clock. A reported weekend of effort did not prevent a rejection.

## What candidates report

Some Glassdoor reviews describe a take-home project for software engineers, most often a small REST-style web app that you
return with tests. The detailed reports are older (one says 2017) and the one readable current guide does not list a
take-home at all, so this is a historical pattern and not a promise. Your invitation email is the real spec.

| | |
|---|---|
| Roles | Software engineer (most reports); some reviews are for other roles and are ignored here |
| Stack | Candidate's choice in the reports we saw; one describes a REST web app |
| Time box | Not stated in the invitation per the reports; candidates describe a weekend or about two days of elapsed time |
| Deliverable | A working project with tests; in some loops, an extension of it during a later round |
| How it is graded | One review lists abstraction, a little algorithmic thinking, REST understanding and test-driven development |

Reviewers disagree on the experience. One was offered a choice between the take-home and a phone screen and called the
take-home easy to medium. One 2017 candidate reports a full weekend of production-quality code and tests, and a rejection
with no explanation. Several complain about silence after submitting. One had a positive outcome and was asked to extend
the project in a later round, which suggests you should leave your code easy to change.

What a current guide says instead: the Aced guide (formerly Exponent), undated in its text but marked as a 2026 guide with
compensation data "as of June 2026", describes a 60-minute technical screen, a "CodeCraft" round implementing a real
business module such as Dasher payout logic, a debugging round in unfamiliar code, and a 60-minute AI-assisted working
session. It does not mention a take-home. The Glassdoor reviews quoted here are undated or dated as noted, and we could not
confirm any of their ratings of difficulty.

### Sources

- [Glassdoor: DoorDash interview reviews](https://www.glassdoor.com/Interview/DoorDash-Interview-Questions-E813073.htm), read 2026-12-13 (seen via search, individual reviews not opened; we cite the listing and not a review ID): several reviewers describe a take-home REST web app, one 2017 candidate describes a full weekend and a rejection without feedback, another describes a choice between take-home and phone screen, and a 2025 review shows the loop still being reported; individual review dates are not confirmed
- [Aced (formerly Exponent): DoorDash software engineer interview guide](https://www.aced.io/guides/doordash-software-engineer-interview), read 2026-12-13 (page loaded, publication date not shown, 2026 guide): lists a coding screen, CodeCraft, debugging and an AI-assisted session; no take-home mentioned

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/doordash-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

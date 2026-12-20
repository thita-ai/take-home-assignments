---
company: Wise
slug: wise
reported_format: "Role-dependent: Wise says some roles get a case study, take-home or technical test; backend interviews include a 60-minute HackerRank CodePair session"
time_box: "take-home time not stated; backend pair programming is 60 minutes (official)"
last_reviewed: 2026-12-13
---

# Wise take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/wise](https://thita.ai/take-home-assignments/wise?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/splitter.py` records shared expenses (one member pays, several share) using exact `Decimal` cents. The baseline splits each expense equally by rounding every share on its own, so the shares can fail to add up to what was paid. Fix that, add weights, and work out who owes whom.

### Requirements

1. Keep the baseline tests green: an even split, an unknown member records nothing, every expense is journaled.
2. Shares must sum to exactly the amount. Distribute leftover cents to the earliest participants in the order given.
3. `add_expense` accepts optional `weights`; shares are proportional and still sum exactly.
4. `balances()` returns the net per member (positive: the group owes them), derived from the journal, summing to zero.
5. `settle_up()` returns `(from, to, amount)` transfers that bring every balance to zero.
6. `NOTES.md`: why you chose your leftover-cent rule, where a float would have gone wrong, and one input where your rule surprises a reader.

### Stretch goals

- `settle_up()` uses at most n minus one transfers for n members.
- An optional `reference` on `add_expense` makes recording idempotent.
- `refund(reference)` appends a reversing entry instead of editing history.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Exact arithmetic, atomic failure, balances that always sum to zero |
| Design | Journal-first: balances derive from entries, nothing is edited in place |
| Tests | Edge cases such as 0.05 split three ways, one participant, zero weights |
| Communication | Honest notes about rounding rules and what happens under concurrency |

### Time box

Four hours. Report what you finished at that point.

### How to check yourself

```
cd companies/wise/starter
make test                 # baseline passes; requirement and stretch tests are skipped
STRETCH=1 make test       # requirement and stretch tests fail until you build them
```

Requirements 2 to 5 are the `Requirements` tests; the three stretch goals are the `Stretch` tests.

## How to stand out

1. Say why you use `Decimal` in the first paragraph of your notes. Money handling is the obvious thing for a reviewer to probe.
2. Treat the exact-sum rule as an invariant and test it with several amounts, not one.
3. Keep the journal the source of truth. A reviewer who can recompute balances from entries trusts the rest.
4. Ask clarifying questions and narrate your thinking: Wise's pairing page names both as criteria.
5. Ask the recruiter whether your exercise is a take-home or a paired session, since Wise lists both, and which language is acceptable.
6. Name your assumptions (who gets the extra cent, what a zero weight means) instead of leaving them implicit.
7. Stay inside the time box and say in your notes what you cut.

## What candidates report

Wise says on its own careers site that some roles include a case study, a take-home challenge or a technical test, and that software engineering may get a paired coding exercise. Its backend pair programming page describes that exercise in detail. We found no readable public account of a Wise take-home's content or time box.

| | |
|---|---|
| Roles | Depends on role; an Android candidate (2023) asked about a take-home, backend loops use pair programming |
| Stack | Backend is mainly Java, but Wise tries to run the session in the language you are most comfortable with (official) |
| Time box | Take-home: not stated. Pair programming: 60 minutes including 5 for your questions (official) |
| Deliverable | Take-home: a solution from a recruiter-sent brief. Pairing: solve a problem with the interviewer in HackerRank CodePair |
| How it is graded | Official criteria for the pairing session: technical competency (clarity, maintainability, efficiency), problem solving and critical thinking (clarifying requirements, trade-offs, edge cases), communication and collaboration |

**Official.** [Wise's engineering interview page](https://wise.jobs/engineering-interviews) (undated; footer 2023) says "in some cases you might be asked to complete a case study, take home challenge or technical test", that the recruiter will share a detailed brief, and that "we may ask you to complete a paired coding exercise" for software engineering. It also says you will be asked open-ended and scenario-based questions about your decision making. It does not say to talk through your submission. [Wise's backend pair programming page](https://wise.jobs/backend-pair-programming-interviews) (the most recent blog date visible on it is 18 August 2026) gives the format and criteria in the table above, and advises asking clarifying questions and narrating your thinking.

**Anecdotal.** A [Blind post](https://www.teamblind.com/post/wise-take-home-project-jjv4bd00) dated 30 April 2023 is an Android candidate asking for help with a Wise take-home; as we read the page it states no time estimate (a search snippet had suggested four hours, which we could not confirm). Glassdoor interview reviews for Wise software roles, seen via search in December 2026 (we did not open individual reviews; dates vary), mention a pair-programming round built around a class with methods to complete, a HackerRank Kotlin token-manager exercise and a payment system design question.

### Sources

- [Wise engineering interviews](https://wise.jobs/engineering-interviews), read 2026-12-13, undated (footer 2023): case study, take-home or technical test depending on role; paired coding for software engineering
- [Wise backend pair programming interviews](https://wise.jobs/backend-pair-programming-interviews), read 2026-12-13, latest date on page 2026-08-18: 60 minutes, HackerRank CodePair, mostly Java, evaluation criteria
- [Wise take-home project (Blind)](https://www.teamblind.com/post/wise-take-home-project-jjv4bd00), read 2026-12-13, posted 2023-04-30: an Android candidate preparing for a take-home; no time estimate on the page as read
- [Glassdoor interview reviews for Wise, software developer, seen via search](https://www.glassdoor.co.in/Interview/Wise-Software-Developer-Interview-Questions-EI_IE637715.0,4_KO5,23.htm), 2026-12-13, listing page, reviews undated here: pair-programming and HackerRank exercises, payment system design (unverified)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/wise-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

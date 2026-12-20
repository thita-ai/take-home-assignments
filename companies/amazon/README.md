---
company: Amazon
slug: amazon
reported_format: "No take-home found for SDE roles; official online assessment, which for SDE II is a coding section (90 minutes), a system design section (about 15 minutes) and work styles, to finish within seven days"
time_box: "SDE II: coding 90 minutes, system design about 15, work styles about 10; Amazon recommends reserving 2 hours. New-grad/full-time SDE page: about 70 minutes coding, 15 work styles, 60 work simulation"
last_reviewed: 2026-12-13
---

# Amazon take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/amazon](https://thita.ai/take-home-assignments/amazon?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A warehouse system lets orders reserve units of a SKU before picking. `starter/reservations.py` has a `Ledger` that tracks stock and reservations. It never oversells, but it has the failures real systems hit: a retried request overwrites state, and reservations never expire.

### Requirements

1. Keep the no-oversell invariant for every sequence of calls.
2. Make `reserve` idempotent: the same order, SKU and quantity again returns True without reserving twice.
3. Reject the same order id with different details.
4. Write `NOTES.md`: the invariants you protect, and the failure cases you tested.

### Stretch goals

- Reservations carry a time to live; `available(sku, now=...)` ignores expired ones.
- Reserve several SKUs for one order atomically (all or none).
- Describe how you would make this safe with two workers writing at once.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Invariants hold under retries, releases and expiry |
| Judgment | Trade-offs stated: reject vs overwrite, expire lazily vs sweep |
| Tests | Edge cases: zero, exact stock, double release |
| Communication | Notes say which invariants exist and how they are enforced |

### Time box

Two hours.

### How to submit to yourself

```
cd companies/amazon/starter
make test
STRETCH=1 make test     # fails until requirements 2 and 3 and the expiry stretch goal are done; multi-SKU and concurrency are not tested, answer them in NOTES.md
```

## How to stand out

1. Check your invitation for which sections you have. SDE II lists coding, system design and work styles; if a work simulation is listed, read its prompts for what is being optimised and stay consistent.
2. Practise explaining a decision in two sentences: what you chose, what you gave up.
3. For coding questions, write the brute force first, then improve; partial credit on hidden tests rewards a correct baseline.
4. Test the empty, single-element and maximum-size inputs yourself.
5. Only the coding section is timed on the SDE II page (90 minutes for two questions); budget per question.
6. Be ready to talk about the same decisions in later interviews, where they tend to turn into leadership-principle stories.
7. Follow the proctoring and tool rules in your invitation exactly.

## What candidates report

We found no public report of a take-home project for Amazon software engineers. What Amazon does publish is its online assessment, which many candidates call a take-home because you do it on your own, on your own schedule. The format differs by level, so check which page applies to you. Confidence is low for any take-home claim and for the format outside the tracks named: both official pages load and are specific, but neither shows a date, each covers only its own level (SDE II, or SDE university and full-time), and the candidate threads we saw were search snippets only.

| | |
|---|---|
| Roles | Software development engineer; the SDE II page and the SDE (university/full-time) page differ |
| Stack | Language of your choice in the assessment editor (not stated officially); the SDE II page asks for syntactically correct code, no pseudocode |
| Time box | SDE II: coding 90 minutes for 2 questions (the only timed section), system design about 15 minutes, work styles about 10 minutes, optional survey about 1 minute; Amazon recommends reserving two hours and says all sections must be completed to submit. SDE (university page): about 70 minutes coding, about 15 work styles, about 60 work simulation (full-time only), survey about 5 minutes; internship about 90 minutes |
| Deliverable | Working solutions to coding problems, a short design answer and work-styles questions (SDE II); the university/full-time page adds a work simulation |
| How it is graded | Not published; candidates describe hidden test cases |

The SDE II page says you have seven days from the date the assessment is sent, and that Amazon notifies you within two days of completion. It does not mention a work simulation for SDE II, so do not prepare for one unless your invitation lists it. The 60-minute simulation appears on the SDE page for full-time roles, where it puts you inside a software scenario and asks you to make engineering decisions. Candidate threads (search snippets) describe two coding questions, sometimes with a simulation.

### Sources

- [Amazon online assessment prep for SDE II](https://atoz.amazon/en-us/jobs/hiring-process/online-assessment/software-development-engineer-ii) (the old amazon.jobs address redirects here), read 2026-12-13, page undated: 90-minute coding, about 15-minute system design, about 10-minute work styles, recommends reserving two hours, all sections required, seven-day window, no work simulation listed
- [Amazon online assessment prep for SDE roles](https://atoz.amazon/en-us/jobs/hiring-process/online-assessment/university/software-development-engineer), read 2026-12-13, page undated: about 70-minute coding, 15 work styles, 60 work simulation (full-time only), 5 survey; "up to two hours of uninterrupted time", may arrive in one or two parts depending on country; internship about 90 minutes without the simulation

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/amazon-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

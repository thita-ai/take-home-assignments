---
company: Instacart
slug: instacart
reported_format: "Varies by role: unconfirmed Glassdoor snippets mention a 48-hour take-home, a streaming REST service and a key/value store implementation"
time_box: "A 48-hour window in one Glassdoor snippet (review date unknown)"
last_reviewed: 2026-12-13
---

# Instacart take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/instacart](https://thita.ai/take-home-assignments/instacart?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/substitute.py` has `pick_substitute(wanted, catalog)`. Given an out-of-stock item and a catalog, it returns the in-stock item in the same category with the closest price, or `None`. Real shoppers have dietary needs and brand loyalty, and a replacement that ignores either makes a customer angry.

### Requirements

1. Keep the baseline tests passing.
2. Write `NOTES.md` explaining what you would measure to know whether substitutions are good, since the right answer here is a judgement, not a fact.
3. Add tests for at least three cases you invent.

### Stretch goals

- `STRETCH=1 make test`: dietary tags on the wanted item must be present on the substitute, and a same-brand item wins when its price is close.
- Return a ranked list of three options with a short reason for each.
- Let a customer's past accepted substitutions influence the ranking, and discuss privacy and cold start.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Hard constraints (diet) cannot be traded away for price |
| Design | Hard filters and soft scores are separate and named |
| Tests | Constraint conflicts are tested, not just the happy path |
| Communication | Notes distinguish what is a rule and what is a judgement call |

### Time box

Four hours, which sits between the reported 48-hour window and a normal evening.

### How to submit to yourself

```
cd companies/instacart/starter
make test
STRETCH=1 make test
```

## How to stand out

1. Separate must-haves from preferences. Dietary rules are constraints; brand is a preference.
2. Ask what a good result is. A short written definition of success lifts a submission above a pure coding answer.
3. Test conflicts: a vegan item with only non-vegan stock should return nothing, not a bad match.
4. Keep the core simple and say what extra data you would want next.
5. For a longer take-home, protect your time: decide up front what you will not build.
6. Write a short README that a non-engineer could follow, since some reports describe business-style review conversations.

## What candidates report

Instacart is reported to use take-homes, but the content and length differ between roles and years. Most reports are Glassdoor snippets we could not open on the original pages, and they concern data, business or engineering roles, so we label which reports concern engineering.

| | |
|---|---|
| Roles | Software engineers; data scientists; strategy and operations (separate case-style assignments) |
| Stack | Not fixed; for engineers, a REST service and a key/value store are mentioned |
| Time box | A 48-hour window in one report (date unknown) |
| Deliverable | A working project with code; for data roles, an experiment review with a recommendation |
| How it is graded | Not stated in the reports we found |

Reports describe these shapes: an online SQL test followed by a screen, a 48-hour take-home and an onsite; an engineering exercise involving a streaming REST project; another involving a key/value store; and for data roles an experiment review where you recommend a decision. Complaints are common in the same posts: long hours, no feedback and a rejection after submitting. All the Glassdoor reviews were seen only as search snippets and their review dates are unknown to us (the review IDs suggest several are from around 2018 to 2020, which is an inference), so none of the engineering formats is confirmed as current.

One Blind post that looks like an Instacart take-home report is not one: a May 2022 Blind post by a senior data scientist candidate asks what to expect and gets no Instacart answer; the "full weekend plus half of Friday" comment on it is about LinkedIn. We therefore do not attribute a weekend-long take-home to Instacart.

There is also an Instacart design-team post about redesigning its content-design take-home. It concerns design candidates, not engineers, and the page did not load for us (HTTP 403), so we only know its title from search; we use it only as evidence that the company thinks about take-home design.

### Sources

- [Glassdoor interview reviews for Instacart](https://www.glassdoor.com/Interview/Instacart-Interview-Questions-E714486.htm), seen via search 2026-12-13, review dates unknown, individual pages not opened: a SQL test, a 48-hour take-home and an onsite with an experiment review for data roles; a streaming REST project; a key/value store implementation
- [Instacart sr data scientist interview, Blind](https://www.teamblind.com/post/instacart-sr-data-scientist-interview-qnzkcunt), 19 May 2022, read 2026-12-13: asks what to expect; no Instacart answer; the weekend-length take-home in the comments is a LinkedIn experience
- [Designing for design hiring, Instacart Design on Medium](https://medium.com/instacart-design/designing-for-design-hiring-reimagining-instacarts-take-home-assignment-for-content-design-a0c39ff47d44), undated as far as we know, 2026-12-13 (page returned 403; title from search only): official post about the company's design-role take-home

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/instacart-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

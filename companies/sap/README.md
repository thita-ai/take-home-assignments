---
company: SAP
slug: sap
reported_format: "Varies: a take-home, a Codility or online assessment, or live coding; reviewers sometimes discuss the take-home afterwards"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# SAP take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/sap](https://thita.ai/take-home-assignments/sap?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small REST-style service layer (no web framework required; plain functions that take and return dictionaries are fine) for purchase invoice approval. An invoice has an amount and currency. Approval rules depend on amount: small invoices need one approver, larger ones two, the largest need a finance director. Use any language, in about four hours.

### Requirements

1. `create_invoice`, `approve(invoice_id, approver)`, `reject(invoice_id, approver, reason)` and `get(invoice_id)` returning a status and the approvals so far.
2. Rules are data, not code: a table of `(max_amount, required_roles)` that you can change without editing logic.
3. An approver cannot approve the same invoice twice and cannot approve their own invoice.
4. Any rejection ends the process; later approvals are refused.
5. Tests for each rule and a README explaining how you would expose this over HTTP and where you would use a database transaction.

### Stretch goals

- Add an escalation rule for invoices pending beyond a deadline using an injected clock.
- Add an audit log that makes every state change reconstructible.
- Describe or build a simple Docker setup for running the tests.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Rules enforced in every order of approvals |
| Design | Rules table separate from engine; clear state transitions |
| Tests | Each rule and every illegal action |
| Communication | README that links the design to a real service and database |

### Time box

Four hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- an invoice just under and just over a threshold needs a different number of approvers;
- the creator cannot approve their own invoice;
- a second approval by the same person is refused;
- after a rejection, an approval is refused;
- changing a threshold in the rules table changes behaviour without code edits.

## How to stand out

1. Ask which assessment you will get. Reports show take-home, Codility and live coding in different loops.
2. If there is a take-home, prepare to be asked many questions about it, including how you would optimise it. One reviewer describes exactly that.
3. For Java and Spring Boot roles, be fluent in REST and basic Docker; reviews mention them.
4. Keep rules as data where the problem allows it; business software changes rules often.
5. Write tests for business rules in the language of the business: given an invoice of this size, who must approve.
6. Prepare short answers on agile and test-driven development, which one reviewer lists.
7. Mention how your solution would run in production: database transaction, concurrency, audit log.

## What candidates report

Glassdoor reviews of SAP describe a mix: some candidates got a take-home that was later reviewed, others a Codility assessment or live coding. Details vary by country and team and we found nothing official.

| | |
|---|---|
| Roles | Software engineer, full stack, AI engineer reviews across several countries |
| Stack | Java and Spring Boot, REST APIs and Docker are mentioned |
| Time box | Unknown |
| Deliverable | Code, which may be reviewed with questions about how you would optimise it |
| How it is graded | Not published |

**What is reported.** Reviewers describe a take-home first for some roles, one with easy to moderate LeetCode-style questions; a reviewed take-home where the interviewer asked many questions about the project including optimisation; a Codility assessment of four questions on APIs, Docker and general concepts; live coding with an easy and a hard problem; a role-based multiple-choice plus coding online assessment followed by two technical rounds and HR.

**Caveats.** Reports come from Singapore, Israel and elsewhere, from several years, and none from SAP. We did not find anything specific to SAP Labs India.

### Sources

- [Glassdoor interview listing for SAP, Glassdoor](https://www.glassdoor.com/Interview/SAP-Interview-E10471.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): take-home then review; assessment variety; online assessment and rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/sap-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

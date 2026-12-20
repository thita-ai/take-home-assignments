---
company: Stripe
slug: stripe
reported_format: "No standard SWE take-home reported; live screen, then onsite with bug squash and integration rounds (a written friction log take-home is listed for product roles)"
time_box: "debugging (bug squash) and integration rounds each 45 to 60 minutes per the aced.io guide"
last_reviewed: 2026-12-13
---

# Stripe take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/stripe](https://thita.ai/take-home-assignments/stripe?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/payments.py` is a small payments ledger. `charge` takes an idempotency key and an amount in minor units; `refund` returns the remaining balance. The baseline creates a second charge when a key is repeated, which in a payments system means charging a customer twice.

### Requirements

1. Repeating a key with the same body returns the original charge id and creates nothing.
2. Repeating a key with a different amount is an error.
3. Refunds never exceed the charge, in any order of calls.
4. `NOTES.md` lists what you would persist, and what has to happen atomically, if this ledger were backed by a database.

### Stretch goals

- Implement `verify_signature(body, signature, secret)` for webhooks with an HMAC and a constant-time comparison.
- Add a retry schedule with exponential backoff for failed webhook delivery, with the clock injectable.
- Reject amounts that are floats or bools.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Money in integer minor units; idempotency holds on every path |
| API design | Clear errors, no surprising side effects |
| Tests | A retry, a conflicting retry and a refund race each have a test |
| Communication | Notes name what is atomic and why |

### Time box

Two hours. The reported onsite exercises are shorter, so also try the first requirement alone in 45 minutes.

### How to submit to yourself

```
cd companies/stripe/starter
make test
STRETCH=1 make test     # fails until requirements 1 and 2 (idempotency) and verify_signature exist; backoff and float/bool rejection have no shipped test
```

## How to stand out

1. Talk while you debug: hypothesis, check, result. The bug squash is graded on diagnosis, so make it visible.
2. Read the failing test before reading any code, and say what it expects.
3. Ignore unrelated failures on purpose and say you are doing so.
4. In an integration task, read the provided API docs end to end before writing a line.
5. Keep the first solution small. Reports say over-engineering is penalised.
6. Use integer minor units for money and say why.
7. Check the tools policy for each round; AI is reportedly not allowed in the integration exercise.

## What candidates report

For software engineers, we found no standard take-home at Stripe. The reports that do recur are two onsite exercises that feel like take-homes done live: a bug squash and an integration round. The only take-home we found in the Stripe guide we read is a written friction log, listed for product roles. Confidence is low for a software-engineer take-home and medium for the onsite format. The aced.io guide is the only third-party source we could read in full, and the official pages we read are undated.

| | |
|---|---|
| Roles | Software engineer |
| Stack | Language-agnostic: Stripe's job listing says "our interview process is language agnostic" |
| Time box | Debugging and integration rounds are each 45 to 60 minutes per the aced.io software engineer guide (relative date "updated 2 days ago"); other sources agree only as snippets |
| Deliverable | A diagnosis and fix in an unfamiliar repo; for integration, "reading a repo and its docs, then wiring API data into output" (aced.io) |
| How it is graded | Stripe says it standardises questions with written rubrics; one prep source says over-engineering is penalised (snippet only) |

The aced.io process page (banner "Updated Dec 2026") describes screens, then a final loop of three to five rounds that can include coding, integration for software engineers and, for product roles, a written friction log take-home. It does not describe a bug squash round or give timings. The separate aced.io software engineer guide does: a debugging round it calls the "Bug Bash" (unfamiliar repository, failing test or open issue, 45 to 60 minutes, external documentation allowed) and an integration round (a small feature against a provided API or SDK, 45 to 60 minutes, AI coding assistants not permitted). Stripe's scaling-engineering guide says that in the bug squash "candidates and interviewers sit side by side to solve a real historical bug in an open-source project". Snippet-only reports mention three to five planted bugs and unrelated failing tests as distractions, and a 2026 snippet adds an AI-assisted coding round; we could not confirm either.

### Sources

- [Stripe interview questions, process and experiences (aced.io, formerly Exponent)](https://www.aced.io/blog/stripe-interview-process), read 2026-12-13, banner "Updated Dec 2026": stages; integration round "reading a repo and its docs, then wiring API data into output"; the written friction log is a take-home for product roles; no mention of a take-home replacing the online assessment
- [Stripe software engineer interview guide (aced.io)](https://www.aced.io/guides/stripe-software-engineer-interview), read 2026-12-13, relative date only ("updated 2 days ago"): stages and onsite rounds; no take-home; debugging ("Bug Bash") and integration rounds 45 to 60 minutes each; AI assistants not allowed in the integration round
- [Scaling engineering organizations (Stripe Atlas guide)](https://stripe.com/guides/atlas/scaling-eng), read 2026-12-13, undated (footer 2026): written rubrics; the Bug Squash uses a real historical bug in an open-source project
- [Stripe job listing, full-stack engineer](https://stripe.com/careers/listing/full-stack-engineer-developer-end-user-experience-platform/6567104), read 2026-12-13, undated: "our interview process is language agnostic"; the page does not mention laptops
- [Stripe software engineer interview guide (Prepfully)](https://prepfully.com/interview-guides/stripe-software-engineer), seen via search snippet, undated, read 2026-12-13: round list; over-engineering penalised
- [Stripe interview discussions (LeetCode discuss)](https://leetcode.com/discuss/), seen via search snippets, undated, read 2026-12-13: candidate reports of the debug round; we could not confirm the exact post

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/stripe-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

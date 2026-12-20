---
company: Mercari
slug: mercari
reported_format: "Official careers page: document screening, a technical assessment including an online coding test, several interviews and an offer meeting. Glassdoor reviews add a take-home service or API exercise (reported in Go and Java) before the interviews"
time_box: "Coding test is taken online at a time that suits the candidate (careers page); take-home time not stated; reviews say the whole process takes three to four weeks or longer"
last_reviewed: 2026-12-13
---

# Mercari take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/mercari](https://thita.ai/take-home-assignments/mercari?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the core of a second-hand marketplace's offers service. A seller lists an item at a price. Buyers can make offers below the asking price. The seller can accept, reject or counter. Only one offer can ever be accepted per item, and accepting reserves the item for a limited time while the buyer pays.

### Requirements

1. A small HTTP-free service layer: `list_item`, `make_offer`, `respond(offer_id, action, counter_price=None)`, `pay(offer_id)`, `expire(now)`.
2. Offer state machine: pending, countered, accepted, rejected, expired, paid. Illegal transitions raise a typed error.
3. Offers are idempotent by a client-supplied key: repeating a request returns the original result.
4. A buyer cannot hold two live offers on one item. An offer below a seller's floor (optional per item) is rejected on creation.
5. Accepting an offer reserves the item for a hold period; if the hold lapses, `expire(now)` releases it and marks the offer expired.
6. Seller and buyer can each list their offers with cursor-based pagination and a stable order.
7. Tests for the full state machine, a double accept and a hold expiry boundary.

### Stretch goals

- A thin HTTP layer with the standard library only, mapping errors to status codes.
- An event log of every transition that a subscriber function can replay.
- A load script that makes many offers and reports the slowest operation.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | One accept per item, no matter the order of calls |
| State machine | Transitions explicit and tested; no silent skips |
| API design | Idempotency keys, typed errors, stable pagination |
| Tests | Races simulated as sequences, expiry boundary, idempotent replay |
| Documentation | README with run instructions, decisions and limits |

### Time box

Four hours, since reports describe tests and documentation as part of the expectation.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask which language the take-home allows; reports mention Go and Java.
2. Treat tests and documentation as part of the deliverable; a reviewer reports both were expected.
3. For an online coding test, practise computer-science and mathematical problems in code, as the careers page describes.
4. Make behaviour at scale explicit in your notes: where the bottleneck is and what you would change.
5. Prepare to discuss your decisions with engineers; the careers page says engineers you would work with review the code.
6. Prepare honest, specific answers about why you want to work on the marketplace and what you value, since the later interviews cover mission, values and fit.
7. Plan for a slow process; reviewers describe three to four weeks or longer.

## What candidates report

Mercari, the Japanese marketplace company, says on its careers page that engineers go through a technical assessment with a coding test, and Glassdoor reviewers describe a take-home exercise too. We found no Mercari engineering-blog post about its interviews. This page reports the careers page and the reviews as separate claims and offers an original practice task on a marketplace domain.

| | |
|---|---|
| Roles | Software engineers, backend in most reports, in Tokyo, Bengaluru and San Francisco |
| Stack | Go and Java are both mentioned for take-homes |
| Time box | The online coding test can be taken at a time that suits you (careers page); take-home time unknown |
| Deliverable | Code checked against evaluation criteria by engineers you may work with (careers page); in reviews, a service with tests and documentation |
| How it is graded | Careers page: evaluation criteria applied by engineers; reviewers mention test coverage and documentation |

The careers page says the engineer process generally has document screening, a technical assessment that includes a coding test of computer-science and mathematical problems solved in code, multiple interviews and an offer meeting. Later interviews look at enthusiasm for the mission, values and culture fit. Glassdoor reports describe a take-home assignment as the first of about five rounds, followed by technical, managerial, director and HR interviews, taking at least a month. One reviewer describes building a publish-subscribe web API intended to scale to a very high request rate, with high test coverage and documentation expected. Others mention a Go task about fixing code and wrapping an existing package, a Java service with API and gRPC endpoints, and a HackerRank-style online test. They span 2018 to 2024 and several offices, so any one may not match your role.

### Sources

Note: Glassdoor returned HTTP 403, so Glassdoor claims come from search snippets we could not open in full. We do not link individual reviews because we could not confirm which one holds which claim; Glassdoor is cited as interview listings, seen via search in December 2026. Review dates are given where a snippet showed one and are otherwise undated.

- [Engineering careers, Mercari](https://careers.mercari.com/job-categories/engineering), undated; the page did not render readable text for us, so seen via search 2026-12-13 (snippet only): selection process, coding test, evaluation by engineers, what interviews assess
- [Glassdoor interview listing for Mercari, Glassdoor](https://www.glassdoor.com/Interview/Mercari-Interview-Questions-E1011401.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): take-home followed by technical, managerial, director and HR rounds (take-home first, multiple rounds); Go fix-and-wrap task, Java service with API and gRPC endpoints, timelines (Software Engineer)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/mercari-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: PayPal
slug: paypal
reported_format: "Multi-day take-home after technical interviews: a web server or API, sometimes followed by a presentation"
time_box: "5-6 days to return it (one guide, updated July 2024); about 8 hours of work (one undated candidate report)"
last_reviewed: 2026-12-13
---

# PayPal take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/paypal](https://thita.ai/take-home-assignments/paypal?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a read API for a merchant's transaction history. The data is a list of records `{id, created_at, amount_cents,
currency, status, customer}` with statuses `completed`, `refunded` and `failed`, timestamps in ISO 8601 UTC. Expose two
operations as plain functions that a thin HTTP layer could call: `list_transactions(query)` for filtered, sorted, paginated
rows, and `summary(query)` for totals per day or per status. Make the query rules and the errors explicit.

### Requirements

1. `list_transactions` supports filters on `status`, `customer`, a `from` and `to` time range (from inclusive, to exclusive)
   and `min_amount_cents`; results are ordered newest first, ties broken by id.
2. Pagination is cursor based with an opaque cursor and a `limit` (default 20, maximum 100). A record inserted while a
   client is paging never causes a duplicate or a skipped row in the pages that client has yet to read.
3. `summary` groups by `day` or `status` and returns count and total per group, per currency, never adding amounts in
   different currencies together.
4. Bad input (unknown status, `to` before `from`, limit out of range, a tampered cursor) returns a structured error with a
   code and a message that says which field is wrong.
5. Money is integer cents; amounts are never formatted inside the core functions.
6. Tests, and `NOTES.md` on API design: resource names, query parameters, error codes and the status code for each error.

### Stretch goals

- An HTTP layer using only `http.server` with JSON in and out.
- An `ETag` for list responses so a client can skip an unchanged page.
- A short presentation outline (five slides) of design and trade-offs.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Filters combine correctly, boundaries of the time range are right, cursors stay stable |
| API design | Clear resources, errors and status codes |
| Tests | Empty results, a range boundary, a tampered cursor, two currencies in one summary |
| Presentation | Can explain decisions in five minutes |

### Time box

Six hours, in line with the eight hours one undated reviewer reports.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Be exact with numbers: integer arithmetic, a stated rounding rule and boundary tests (money tasks, if you get one, need the same care).
2. Design error responses as carefully as success responses.
3. Expect production-grade scrutiny; add logging, validation and tests.
4. Prepare a short presentation; one report included one.
5. Explain your solution aloud as you build; one candidate says explaining well was not enough, so quality of the code must back it up.
6. Mind the effort: one reviewer lost most of a weekend.
7. Prepare for pair programming and system design afterwards.

## What candidates report

PayPal reviewers describe a take-home after the technical interviews, usually a service or API, with a deadline of about a week. The effort and language vary by team and country. Confidence is low: the one source that gives the 5-6 day deadline is a prep guide (updated July 2024, over two years ago) that does not describe the task, the Tokyo task report is from October 2023, and the other reports are undated or only dated in snippets.

| | |
|---|---|
| Roles | Backend engineer, software engineer |
| Stack | Scala or Rust web server in a Tokyo report; unspecified elsewhere |
| Time box | 5-6 days to return per a prep guide updated July 2024; about 8 hours or most of a weekend per one undated reviewer |
| Deliverable | An API or web server, in one case followed by a presentation |
| How it is graded | Unknown; one candidate says it was production-grade coding |

One loop reported: a 45-minute recruiter screen, a one-hour technical experience interview with two engineers, then the take-home. A Tokyo backend candidate was asked to implement a web server for forex or a restaurant and was rejected a week after submitting despite explaining the solution well. A 2024 report describes an API take-home and a presentation, with a rejection before presenting. Later rounds reportedly include pair programming, system design, a project experience interview and a hiring manager interview.

### Sources

- [Prepfully: PayPal software engineer interview guide, published 22 August 2021, updated 27 July 2024](https://prepfully.com/interview-guides/paypal-software-engineer), read 2026-12-13 (page loaded): says that after the technical phone screen "you may get a take-home assignment which you will have to complete in 5-6 days", and that the onsite is five interviews (pair programming, system design, behavioral, project experience, hiring manager); the page does not describe the task itself
- [Taro: PayPal interview experiences](https://www.jointaro.com/interviews/companies/paypal/), read 2026-12-13 (listing; the page returned HTTP 429, so a snippet only): a backend engineer, Tokyo report dated 2 October 2023 (no offer) with a web server take-home in Scala or Rust; the date comes from the report title
- [Glassdoor interview listing for PayPal, Glassdoor](https://www.glassdoor.com/Interview/PayPal-Interview-Questions-E9848.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): a 45-minute recruiter screen, a one-hour technical interview with two engineers, then a take-home (software engineer); an API take-home and a presentation (backend developer; listing page; the review date was not visible, the review is described in the search result as 2024)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/paypal-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

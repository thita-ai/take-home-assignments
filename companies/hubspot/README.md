---
company: HubSpot
slug: hubspot
reported_format: "Take-home of about three hours: fetch data from an API, transform it, post the result to another endpoint (candidate reports on Glassdoor, mostly 2025-2026, plus third-party summaries; no official source)"
time_box: "About 3 hours in several reports"
last_reviewed: 2026-12-13
---

# HubSpot take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/hubspot](https://thita.ai/take-home-assignments/hubspot?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Two warehouses expose their stock as paginated feeds (`/feed/a?page=N` and `/feed/b?page=N`, each page returns items and a `next` page
number or null). `starter/job.py` reads both feeds, sums quantity per SKU (case-insensitive) and reports SKUs that are only in one feed or
have different totals. Make it production-minded: it must cope with a failing API, bad rows and large feeds.

### Requirements

1. The baseline end-to-end test keeps passing against the local fake server.
2. Unit-test `reconcile` on its own with at least four cases (duplicates inside a feed, mixed case, empty feed, matching totals).
3. Write `NOTES.md` on failure handling: what you retry, what you do not, and why.

### Stretch goals

- Retry a 503 on a page fetch (`STRETCH=1 make test`).
- Skip rows with a missing sku instead of crashing (`STRETCH=1 make test`).
- Stop reading a feed that never ends (a `next` that loops back), and say how you detect it.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Output matches the described shape exactly, including sorting and pagination |
| Design | Fetching, summing and comparing separated; HTTP details in one place |
| Tests | Fake server, malformed rows, a failure path |
| Communication | A README that says how to run it in one command |

### Time box

Three hours, matching the reports.

### How to submit to yourself

```
cd companies/hubspot/starter
make test
STRETCH=1 make test
```

## How to stand out

1. Follow the output rules to the letter; reports say rules had to be met for the result to be accepted. Re-read them at the end. In the practice task, that means the exact report shape and sort order.
2. Separate fetching, pagination, summing and comparing into functions you can test without a network.
3. Handle errors you can name: timeouts, non-200, an empty page, malformed rows, a `next` that never ends.
4. Do not hard-code secrets or base URLs; read them from arguments or environment.
5. Commit a README with a one-command run and the language version.
6. Keep to three hours. Reports say the limit is a stated rule.
7. Add one test you are proud of, such as the same SKU in different case across two pages.

## What candidates report

Several Glassdoor reviews seen in search (some 2025 and 2026, one 2018) describe the same shape of take-home for HubSpot engineers. The reports are anonymous and mostly
from London, Dublin and US candidates. We found no official HubSpot description.

| | |
|---|---|
| Roles | Software engineer, including a senior-level report |
| Stack | Any language, according to one report |
| Time box | About 3 hours (several reports) |
| Deliverable | A program that fetches from an API endpoint, manipulates the JSON and posts the result to a different endpoint |
| How it is graded | Unknown. One report says a set of rules had to be followed for the post to be accepted |

**What recurs.** The fetch, transform, post pattern, a three-hour limit, and placement early in the process: after a recruiter call or alongside a
phone screen. One report describes the logic as similar to LeetCode problems, and a senior report mentions a substring-counting problem.
Some candidates said they heard nothing after submitting.

**What is a single report.** The substring problem and the any-language statement come from one account each.

### Sources

- [Glassdoor interview reviews for HubSpot, software engineer roles](https://www.glassdoor.com/Interview/HubSpot-Interview-Questions-E227605.htm), seen via search, read 2026-12-13 (individual review dates not confirmed; the search results include 2025 and 2026 reviews and an older 2018 one). The review pages returned 403 when fetched, so only search summaries were read: 3-hour limit, fetch an API, transform, POST the result, any language in one report, pass/fail grading in one third-party summary
- [interviewing.io: HubSpot interview questions](https://interviewing.io/hubspot-interview-questions), seen via search, undated, read 2026-12-13 (search summary only): the 3-hour clock starts when the emailed link is opened; a correct solution returns a 200 status
- [Interview Query: HubSpot software engineer guide](https://www.interviewquery.com/guides/hubspot-software-engineer), seen via search, undated, read 2026-12-13 (search summary only): fetch JSON, transform, POST back, graded pass or fail

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/hubspot-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

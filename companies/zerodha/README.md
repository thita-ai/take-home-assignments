---
company: Zerodha
slug: zerodha
reported_format: "One Glassdoor review reports an immediate task to build a web app with Django and Vue.js, submitted within two days; prep-site guides (one undated, one updated October 2026) differ on whether a practical task is standard, followed by technical interviews and a fit round"
time_box: "Submitted within two days (one report); not otherwise stated"
last_reviewed: 2026-12-13
---

# Zerodha take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/zerodha](https://thita.ai/take-home-assignments/zerodha?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Given a day's trades (symbol, buy or sell, quantity, price in paise, timestamp), compute positions and profit.

### Requirements

1. `positions(trades)` returns for each symbol the net quantity and average buy price of the open quantity.
2. `realised_pnl(trades)` computes profit on closed quantity matching sells to earlier buys in first-in, first-out order.
3. Short selling is rejected with a clear error unless enabled by a flag.
4. `day_pnl(trades, last_prices)` adds unrealised profit for open quantity using the supplied last prices.
5. Output integer paise; round half away from zero only where division is needed, and document where.
6. Tests: partial sells across two buys, a sell larger than holdings, zero trades, the same symbol traded at several prices.

### Stretch goals

- Brokerage and tax lines as a configurable fee table.
- A small HTTP layer (standard library) exposing positions as JSON.
- Streaming mode that updates positions per trade in constant time.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | FIFO matching and integer money |
| Design | Pure functions, small types |
| Tests | Partial fills and error cases |
| Notes | Assumptions on rounding and fees |

### Time box

Two to three hours, with a short README.

### How to submit to yourself

If the task is a web app, as in the one report, add a minimal front end or API and a README on how to run it.

## How to stand out

1. If you receive a build task, finish it fully: reports suggest it may be the main filter.
2. Respond quickly and submit cleanly; one reviewer submitted in two days and heard about the role being filled.
3. Know the stack that reports name for a given role: Django and Vue.js for the one Python report.
4. Keep the solution simple and readable rather than heavily abstracted.
5. Use integers for money and say so.
6. Expect a culture-fit conversation after technical rounds, per prep guides; treat those as secondary.
7. Ask the recruiter what the task covers and how long it should take.

## What candidates report

Zerodha is an Indian stockbroker and trading platform company. We found a few anonymous reports of an early build task and no official description. This page is about Zerodha, not Rainmatter, for which we found no developer assignment reports.

| | |
|---|---|
| Roles | Junior Python developer (2021), backend developer at Zerodha Fund House (2024) |
| Stack | Django and Vue.js in the one assignment report |
| Time box | One candidate submitted in two days; no hours stated |
| Deliverable | A web app built to a given task |
| How it is graded | Not stated; the same candidate says the task was easy and doable |

**What recurs.** The two prep guides we opened both describe a recruiter step, then a role-dependent task where used, then technical conversations and a fit conversation; one calls the task a small practical program, the other says there is no standard take-home. Neither is first-hand.

**What is a single report.** The 2021 reviewer who got the task immediately and then heard the role had been filled; a May 2021 Bengaluru review that said there were no questions, only the task; a February 2024 backend developer at Zerodha Fund House whose HR said the first three rounds mattered most, without mentioning an assignment.

**What we could not find.** The task content, a time box or recent reports.

### Sources

- [Glassdoor interview reviews for Zerodha](https://www.glassdoor.com/Interview/Zerodha-Interview-E823908.htm), junior Python developer, May 2021 (Bengaluru) per the search result, seen via search, read 2026-12-13 (page not opened, review-specific IDs dropped; more than five years old): Django and Vue.js task
- [LeetCode Discuss: Zerodha Fund House, backend developer, Bengaluru, Feb 2024](https://leetcode.com/discuss/post/4852860/zerodha-fund-house-backend-developer-bengaluru-feb-2024-ghosted), February 2024 per its title, read 2026-12-13 (HTTP 403 on fetch; search summary only): process described by HR, no assignment mentioned
- [DesignGurus: Zerodha interview process round by round](https://www.designgurus.io/answers/detail/what-is-the-zerodha-interview-process-like-round-by-round), undated (no date on the page), read 2026-12-13 (page opened): third-party outline with a practical task, the guide's claimed public example being fetch a zip, extract a CSV, process rows; not first-hand, original public description not found
- [Hyring: Zerodha interview process and experience](https://hyring.com/jobseeker-toolkit/interview-questions/company/zerodha), published 25 May 2026, updated 16 October 2026, read 2026-12-13 (page opened): third-party outline; "role task, where used" varies by role, no standard take-home described

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/zerodha-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

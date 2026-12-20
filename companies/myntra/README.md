---
company: Myntra
slug: myntra
reported_format: "No take-home found. Recent reports (seen via search, not all openable) describe an online assessment (MCQs plus two coding questions) and DSA-heavy technical rounds; one undated senior-engineer report (page updated 12 July 2025) describes a machine coding first round on a mini e-commerce back end"
time_box: "Not applicable for a take-home; the machine coding account gives no time"
last_reviewed: 2026-12-13
---

# Myntra take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/myntra](https://thita.ai/take-home-assignments/myntra?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an inventory service for size variants of products during a sale.

### Requirements

1. `stock(sku, size, qty)` sets available stock.
2. `reserve(user, sku, size, qty, now)` holds items for ten minutes; it fails if not enough are free, counting active holds.
3. `confirm(hold_id, now)` converts an unexpired hold to a sale; an expired one fails.
4. Expired holds release stock automatically when `now` advances (no background thread: compute lazily).
5. A user may hold at most three units of a sku in total.
6. Tests: expiry boundary, two users racing for the last unit in sequence, over-limit holds, confirming twice.

### Stretch goals

- Thread safety with a lock per sku, and a test using threads.
- A waitlist that auto-holds for the next user when a hold expires.
- Replace lazy expiry with a heap of expiry times and compare.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Available = stock minus active holds minus sold |
| Time handling | An injected clock, no sleeps |
| Tests | Boundaries on the ten-minute edge |
| Design | Clear types, small functions |

### Time box

Two hours for the core, three for stretch goals.

### How to submit to yourself

Run every test twice, once with shuffled order, to find hidden state.

## How to stand out

1. Prepare for the online assessment: reports describe MCQs and two coding questions on a hiring platform.
2. Drill sliding window, arrays and sorting, dynamic programming and binary search, all named in reports.
3. Treat both technical rounds as eliminatory and DSA-heavy, as reported.
4. Prepare project stories for the managerial round.
5. Do not assume machine coding: it appears only in one undated report; ask the recruiter anyway.
6. Practise explaining the time and space complexity of every solution.
7. Check the date of any account you rely on.

## What candidates report

Myntra is the Indian fashion e-commerce company, part of Flipkart's group. We found no public report of a multi-day take-home as of Dec 2026. The reports we found are an online test and technical interviews, plus one old machine coding mention.

| | |
|---|---|
| Roles | Six-month SDE intern (May 2026), SDE (Glassdoor 2025), senior software engineers (older) |
| Stack | Not stated |
| Time box | Not stated for any take-home |
| Deliverable | An online assessment with 15 multiple-choice questions and two coding questions (intern and 2025 reports) |
| How it is graded | Eliminatory technical rounds that are heavy on data structures and algorithms; a managerial round on experience and projects |

**What recurs.** An online assessment on a hiring platform, followed by two technical rounds focused on DSA, then a managerial round. Reports mention sliding window, sorting and arrays, dynamic programming and binary search.

**What is a single report.** The undated senior engineer account whose first round was machine coding: a paper question to build a mini in-memory e-commerce back end with admin product management and two payment options (direct, and EMI with a per-user credit limit). The page was last updated 12 July 2025; the interview date is not stated.

**What we could not find.** A recent machine coding round, or any take-home.

### Sources

- [LeetCode Discuss: Myntra Ramp Up, six-month SDE internship](https://leetcode.com/discuss/post/8242610/myntra-ramp-up-interview-experience-6-mo-qdax/), May 2026 per the search result, read 2026-12-13 (HTTP 403 on fetch; claim taken from the search summary only): assessment with 15 MCQs and two coding questions, then two technical rounds; intern track only
- [LeetCode Discuss: My Myntra SDE interview experience](https://leetcode.com/discuss/interview-experience/7243236), undated, read 2026-12-13 (HTTP 403 on fetch; search summary only): SDE loop
- [GeeksforGeeks: Myntra interview experience, five years experienced, senior software engineer](https://www.geeksforgeeks.org/?p=370480), page last updated 12 July 2025, interview date not stated, read 2026-12-13 (page opened): machine coding first round, paper question, mini in-memory e-commerce back end with direct and EMI payments
- [Glassdoor interview reviews for Myntra](https://www.glassdoor.com/Interview/Myntra-Interview-E508705.htm), software role, seen via search, read 2026-12-13 (2025 review dates; page not opened, review-specific ID dropped): assessment then DSA-heavy rounds as summarised
- [Naukri Code360: Myntra interview experiences](https://www.naukri.com/code360/interview-experiences/myntra), undated, read 2026-12-13 (HTTP 403 on fetch; search summary only, described as 2015 to 2022 campus accounts)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/myntra-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Groww
slug: groww
reported_format: "A timed machine coding round of about 1 to 2 hours in reports from 2022 to September 2026 (LLD and working code), after an online screen and a data-structures round, and before a high-level design or hiring manager round; no multi-day take-home found"
time_box: "About 1 to 2 hours (machine coding round, live); 1.5 hours in an April 2026 report, 1 hour in a September 2026 report"
last_reviewed: 2026-12-13
---

# Groww take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/groww](https://thita.ai/take-home-assignments/groww?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a service that runs monthly investments into funds and reports holdings and gains.

### Requirements

1. `add_sip(user, fund, amount, day_of_month)` registers a plan; reject non-positive amounts and invalid days.
2. `run_date(date, nav_lookup)` executes every plan due that day, buying units at the net asset value for the date, to six decimal places, rounded down.
3. A day missing from a short month runs on the month's last day.
4. `holdings(user)` lists units, invested amount and current value per fund given a lookup.
5. `redeem(user, fund, units, date, nav_lookup)` sells the oldest units first and returns the realised gain split by lot.
6. Tests: month end, a paused plan, redeeming more than you hold, two lots with different prices.

### Stretch goals

- `pause` and `resume` for a plan, with catch-up rules stated.
- A report of annualised return using a simple approach, with the formula stated.
- Concurrent runs for different users with a lock per user.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| OOP and LLD | Clear entities: plan, lot, holding |
| Working code | Features run from a driver, tests pass |
| Data structures | Justified: per-user, per-fund lot queues |
| Scalability notes | What breaks at many users, what you would change |

### Time box

Two hours, live-style. Practise it with a timer and no autocomplete help beyond your normal setup.

### How to submit to yourself

Run a driver `main` that exercises each requirement, as the reports describe, then walk it aloud.

## How to stand out

1. Read the whole problem and write the class list before coding; reports stress object relationships.
2. Be ready to justify each data structure you pick.
3. Get working code first, in a runnable driver; then improve design.
4. Leave five minutes to talk about scalability, since one rejection cites it.
5. Prepare for variants beyond the common expense-splitting prompt, such as order matching with partial fills.
6. Know the rounds around it: an online screen, a data-structures round and a design round are reported.
7. For frontend roles, practise building a small API-backed app with search and navigation quickly.

## What candidates report

Groww is the Indian investing platform (stocks, mutual funds and more). Candidates do not usually describe a take-home to complete over days. They describe a machine coding round: a problem solved live in an IDE in roughly two hours. Because many candidates treat this round as the "assignment", we cover it here.

| | |
|---|---|
| Roles | SDE-I, SDE-II and SDE-III, backend and frontend |
| Stack | Language of your choice for backend reports; React for one 2021 frontend report |
| Time box | About 1 to 2 hours depending on the report (2 hours in April and July 2025; 1.5 hours in April 2026; 1 hour in September 2026), including time to understand the problem |
| Deliverable | Working code with the given features, tests or driver run from a main class |
| How it is graded | OOP and low-level design, working code, choice of data structures, relationships between objects, scalability thinking |

**What recurs.** A machine coding round after an online screen and a data-structures round, and a high-level design or hiring-manager round after it. A prompt about splitting shared expenses is the most cited, and an April 2026 report describes a stock-broker order-matching prompt with partial fills.

**What is a single report.** A 2021 frontend task to build a React app with API integration, search, a table and a detail page; a rejection in April 2025 where the feedback was to focus more on scalability; a report where the round leaned on OOP, LLD and being able to show working code.

**What we could not find.** Any multi-day take-home, or an official description. Every LeetCode and Glassdoor page returned 403 to our fetch, so the dates and details below come from search results and snippets, not from reading the posts.

### Sources

- [LeetCode Discuss: SDE2 at Groww interview experience](https://leetcode.com/discuss/post/8021077/), April 2026 per search results, read 2026-12-13 (403; search snippet only): backend, three technical rounds plus hiring manager and HR, machine coding about 1.5 hours, stock-broker order matching with partial fills
- [LeetCode Discuss: Groww SDE-II, Bengaluru, April 2025](https://leetcode.com/discuss/post/6683943/), April 2025, read 2026-12-13 (403; search snippet only): 2-hour machine coding round, rejection, feedback to focus on scalability
- [LeetCode Discuss: Groww SDE I, Backend, May 2022](https://leetcode.com/discuss/interview-experience/2093891/groww-sde-i-backend-may-2022), May 2022, read 2026-12-13 (403; search snippet only): about 1.5 hours round including time to understand the question
- [LeetCode Discuss: Groww SDE-II, Bengaluru, July 2025](https://leetcode.com/discuss/post/7046387/groww-sde-ii-bengaluru-july25-by-anonymo-sqwx/), July 2025, read 2026-12-13 (403; search snippet only): 2-hour machine coding round, Splitwise-style app tested from a main class
- [LeetCode Discuss: Groww SDE-2, 1.5 YOE, September 2026](https://leetcode.com/discuss/post/8539548/groww-sde-2-interview-experience-15-yoe-g5r4h/), September 2026, read 2026-12-13 (403; search snippet only): machine coding as a 1-hour first round, then a 1-hour HLD round
- Glassdoor interview reviews for Groww, software engineer, seen via search, December 2026 (review pages not loaded): [Groww interview listing](https://www.glassdoor.com/Interview/Groww-Interview-Questions-E2549469.htm), read 2026-12-13

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/groww-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

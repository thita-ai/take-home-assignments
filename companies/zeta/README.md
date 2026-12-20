---
company: Zeta
slug: zeta
reported_format: "Unclear and weak: one May 2019 report (role unclear, possibly frontend) of a 2-hour food-app coding assignment; a GeeksforGeeks SDE-1 account (updated 2023) has no take-home"
time_box: "about 2 hours (a single May 2019 report; seven years old)"
last_reviewed: 2026-12-13
---

# Zeta take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/zeta](https://thita.ai/take-home-assignments/zeta?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small savings-interest calculator in plain Python. A savings account has dated events (deposit or withdrawal, whole
paise) and a table of rate tiers in basis points, for example `[(0, 300), (10_000_000, 400), (100_000_000, 600)]`, meaning
3.00% on the part of the balance below 10,000,000 paise, 4.00% on the part from there up to 100,000,000, 6.00% above.
Interest is earned each day on the end-of-day balance, accrues at the actual number of days (a year has 365 days for this
exercise), and is credited on the last day of each month.

### Requirements

1. Money is integer paise and rates are integer basis points. No floats anywhere.
2. Tiers are marginal: each slice of the balance earns its own rate. A balance of 12,000,000 paise earns 3.00% on the
   first 10,000,000 and 4.00% on the other 2,000,000.
3. The balance for a day is the balance after every event dated that day. Withdrawals that would take the balance below
   zero are rejected and change nothing.
4. Accrue exactly, using integer numerators over a fixed denominator, and credit `floor(accrued)` at month end, carrying the
   fractional remainder into the next month so no paisa is created or lost over a year.
5. `month_statement(events, tiers, year, month)` returns one row per day (date, closing balance, accrued so far) and the
   credited amount. Hand check: 10,000,000 paise at a single 300 bps tier for a 30-day month accrues 24,657 paise (the exact
   value is 24,657.53).
6. `NOTES.md`: your rounding policy and why, and what you would store in a database so a month can be recomputed.

### Stretch goals

- Use the real length of the year (366 in a leap year) for each day, and test a month that crosses a year end.
- A backdated deposit arrives after a month was credited: produce the correcting entry rather than rewriting history.
- Closing an account mid-month pays out the interest accrued so far.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Marginal tiers, tier boundaries and the carried remainder are right; the hand check passes |
| Fintech sense | Integer money, a stated rounding policy, no history rewritten |
| Design | Pure functions over plain data; the tier rule is in one place |
| Communication | Notes explain the rounding choice and what a database would store |

### Time box

Two hours, matching the length of the single May 2019 report (the only time box we found, and seven years old); add an hour for the stretch.

### How to submit to yourself

No starter for this one. Write tests with `unittest` and run `python3 -m unittest discover -s tests -v`. Include the hand check
from requirement 5, a balance exactly on a tier boundary, a withdrawal that would overdraw, and a twelve-month run whose
credits plus the final remainder equal the exact yearly accrual.

## How to stand out

1. Use integer money and say so.
2. Make "no paisa created or lost" an assertion in your tests: credited interest plus the carried remainder equals the exact accrual.
3. Explain isolation levels and what anomaly each prevents.
4. Know pagination: offset versus cursor and why cursors are stable.
5. For frontend roles, prepare a machine-coding session in React and CSS.
6. Know ACID and SQL versus NoSQL; the report lists them.
7. Verify which Zeta process applies to you; reports are sparse and mixed.

## What candidates report

This page is about Zeta, the Indian fintech and banking-technology company (zeta.tech), not Zeta Global. The evidence for a take-home is weak and old: one Glassdoor report from May 2019, seen as a search snippet, of a single-round coding assignment (a food-ordering app in two hours; the role is unclear and may be frontend), plus vaguer snippets we could not confirm. A GeeksforGeeks SDE-1 report (last updated September 2023) has no take-home. We could not confirm which Zeta each Glassdoor report refers to. Confidence is low.

| | |
|---|---|
| Roles | SDE-1 (off-campus, frontend) in the GeeksforGeeks report; a May 2019 Bengaluru report with an unclear role (listed among frontend reviews); a July 2019 SDE-2 backend report with a DSA round and a system design round |
| Stack | Java, Spring, REST, PostgreSQL or MySQL, messaging and microservices in job postings; JavaScript, React and CSS for the frontend round |
| Time box | About 2 hours for the May 2019 assignment (one report); the GeeksforGeeks rounds are 60 minutes, 75 minutes and 30 minutes |
| Deliverable | A small food-ordering app with routing, a cart and checkout, and an item page (May 2019); DSA problems and role-specific questions otherwise |
| How it is graded | Unknown |

The GeeksforGeeks account has three rounds with no take-home: a one-hour DSA round with two problems (longest common prefix and a coin-division problem with memoization), a 75-minute role-specific round on JavaScript, React and CSS, and a 30-minute managerial and HR round covering basic Python, SQL versus NoSQL, ACID, pagination and CI/CD. Snippets also mention an online test and a vaguely worded later assignment; we could not confirm their dates or details, so we do not rely on them. Zeta's site describes a cloud-native, API-enabled platform called Tachyon for issuance, processing, lending, core banking and risk.

### Sources

- [Zeta interview experience for SDE-1, off-campus (GeeksforGeeks)](https://www.geeksforgeeks.org/?p=1060474), last updated 2023-09-14, read 2026-12-13: three rounds (60 minutes, 75 minutes, 30 minutes), no take-home
- [Glassdoor interview listing for Zeta, Glassdoor](https://www.glassdoor.com/Interview/Zeta-Interview-Questions-E1533308.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): a single-round, 2-hour food-app coding assignment; role unclear; company identity unverified (Bengaluru, May 2019; review dated May 2019); an SDE-2 backend report with DSA and system design rounds; a vague mention of an online test and a later assignment (software development engineer)
- [Zeta engineering blog](https://www.zeta.tech/us/resources/blog/category/engineering/page/3), undated, read 2026-12-13 (search snippet only): an official engineering blog exists; it says nothing about hiring
- [Zeta lead SDE backend posting](https://jobs.lever.co/zeta/8fd94089-5fb6-438f-9e29-ca99c598217f), undated, read 2026-12-13 (search snippet only): a job posting listing the stack

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/zeta-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

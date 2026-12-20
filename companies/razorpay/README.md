---
company: Razorpay
slug: razorpay
reported_format: "No take-home found; reports describe a live, timed machine-coding round"
time_box: "1 to 2.5 hours depending on the report (live)"
last_reviewed: 2026-12-13
---

# Razorpay take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/razorpay](https://thita.ai/take-home-assignments/razorpay?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory coupon and discount engine for a checkout. Coupons have a code, a type (percentage or flat), a minimum cart value, a maximum discount, an expiry and a usage limit per user. `apply(cart, code, user, now)` returns the discounted total or a specific reason it was rejected.

### Requirements

1. Amounts in integer paise; percentage discounts round down.
2. All rejection reasons are distinct and testable: expired, below minimum, limit reached, unknown code.
3. Usage counts update only on successful application, and replaying the same order id does not consume another use.
4. Add a command-line or function-level demo that runs in one command.
5. `NOTES.md`: how you would extend this to stackable coupons.

### Stretch goals

- Stackable coupons with a defined order of application.
- A rule that a coupon applies only to certain categories in the cart.
- Thread-safe usage counting.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Working code | Runs and passes its own tests under time pressure |
| Extensibility | New coupon types need little change |
| Edge cases | Rounding, expiry boundaries, replays |
| Communication | You explain the design while coding |

### Time box

Ninety minutes, live-style: talk through your plan for ten minutes, code for seventy, test and explain for ten.

### How to submit to yourself

Run the demo command and then pretend an interviewer asks for a new coupon type; time how long it takes to add.

## How to stand out

1. Plan out loud for the first ten minutes before coding.
2. Get a runnable skeleton early, then deepen it.
3. Use clear class or module boundaries; reports say extensibility matters for senior roles.
4. Handle edge cases explicitly and say so.
5. Use integer paise for money.
6. Keep your IDE ready and fast; you code in your own environment.
7. Practise typical systems: parking lot, Splitwise, ATM, LRU cache.

## What candidates report

We found no public report of a take-home at Razorpay. Candidates describe a live machine-coding round, where you build a small working system under a timer while an interviewer watches. It resembles a take-home in the problem style, but it is not done alone at home. Confidence is medium, not high: the one page we could read is a single candidate account dated 23 July 2025 for a product development engineer role, and the other reports are undated or snippet-only. They agree on the live machine-coding format, but none is an official Razorpay description.

| | |
|---|---|
| Roles | Product development engineer, SDE II, SSE |
| Stack | Language of your choice in your own IDE |
| Time box | The page we read says the round was scheduled for "1.30 min" (we read that as 1.5 hours; the page does not say); reports elsewhere range from 1 to 2.5 hours |
| Deliverable | A working, runnable solution with edge cases handled, sent by email during or after the call |
| How it is graded | Working functionality first; for senior roles, modular and extensible code |

In the GeeksforGeeks account we read, the interviewer shared a problem document on Google Meet, the candidate discussed a plan, coded in their own IDE, explained edge cases and emailed the code during the call. The problem was a parking system for different vehicle types. Snippets mention an in-memory Splitwise, a survey service, an ATM and an in-memory key-value store with an LRU cache. Some reports add a HackerRank test before the machine-coding round.

### Sources

- [Razorpay product development engineer interview (GeeksforGeeks)](https://www.geeksforgeeks.org/razorpay-product-development-engineer-interview/), read 2026-12-13, last updated 2025-07-23: live machine-coding round on Google Meet, own IDE, code emailed during the call, parking-system problem; scheduled time given as "1.30 min" (probably 1.5 hours)
- [Glassdoor interview reviews for Razorpay (listing)](https://www.glassdoor.com/Interview/Razorpay-Interview-Questions-E1146550.htm), read 2026-12-13 (not opened; review snippets seen via search, undated): HackerRank test then low-level design or machine coding

Also seen via search and not opened, so no links: a LeetCode Discuss post on a Razorpay SSE interview (December 2024; round structure) and another LeetCode Discuss post on an SDE II interview (undated; machine-coding round).

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/razorpay-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

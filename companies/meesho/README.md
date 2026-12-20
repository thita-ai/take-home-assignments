---
company: Meesho
slug: meesho
reported_format: "No take-home found. A timed machine-coding round, in-memory and object-oriented, is reported for SDE-1 (car pooling, 60 minutes, 2025) and SDE-3 (inventory service, April 2026)"
time_box: "60 minutes in one dated campus report (July 2025); other durations unconfirmed"
last_reviewed: 2026-12-13
---

# Meesho take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/meesho](https://thita.ai/take-home-assignments/meesho?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory price-rule engine for a reseller marketplace. A product has a base price in paise and a category. Rules are added to the engine at runtime. Given a cart
of `(product_id, quantity)` lines, the engine returns the final price of each line and the cart total.

Rule types:

- **Percent off a category**, with an optional minimum quantity per line.
- **Flat amount off the cart** when the cart total before the rule passes a threshold.
- **Buy N get one free** on a single product.

When several rules apply, they run in a priority order given when the rule is added; ties break by insertion order. A rule never makes a line price negative.

### Requirements

1. Command-line or function interface: `add_product`, `add_rule`, `price_cart`. Python, Java or any language you will use in the real round.
2. Integer arithmetic throughout, rounding down on percent discounts.
3. Clear extension point: adding a fourth rule type touches one new class, not the engine.
4. A runnable driver that shows three sample carts, and at least eight unit tests.

### Stretch goals

- Rule stacking limits: at most two rules per line.
- A `explain(cart)` method that lists which rules fired and what each took off.
- Thread safety for concurrent `add_rule` and `price_cart` calls.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Working code | All three rule types work end to end |
| Design | A rule interface with one implementation per type; the engine is closed to change |
| Edge cases | Zero quantity, unknown product, discounts larger than the price |
| Tests | Priority and tie-break behaviour covered |
| Communication | You state assumptions before coding |

### Time box

Ninety minutes, a little longer than the one 60-minute report so you have room for tests. Spend the first 15 on assumptions and the design sketch.

### How to submit to yourself

Run your driver and the tests. Then read your code with the engine file only and ask: could someone add a rule without editing it?

## How to stand out

1. Spend the first 15 to 20 minutes clarifying requirements out loud, as candidates advise.
2. Get one feature fully working before starting the next; one report describes a rejection after only one of two features worked.
3. Explain your approach before you type.
4. Use interfaces for the parts that will change, and nothing more.
5. Keep entities small and named after the domain.
6. Leave time to run the whole flow once end to end.
7. Be ready to discuss concurrency, since a reported prompt involved it.

## What candidates report

We found no public report of a take-home assignment at Meesho as of December 2026. What candidates do describe is a machine-coding round: a timed, live
exercise in which you build a small working system, usually in memory. This page treats that round as the closest equivalent and says so. The practice task
below is original and is not Meesho material.

| | |
|---|---|
| Roles | SDE-1 (including open campus), backend developer, SDE-3 |
| Stack | Your choice of language in most reports; HackerRank, HackerEarth or your own IDE are mentioned |
| Time box | 60 minutes in the one dated campus account we could read (July 2025); the SDE-3 inventory post does not state a duration, and longer figures we saw only in unread search summaries |
| Deliverable | A working, in-memory system with the requested features, then a discussion of the approach |
| How it is graded | Unknown. Candidates stress explaining your approach and clarifying assumptions, and one reports being rejected after finishing only one of two features |

**What recurs.** An in-memory service. The SDE-3 inventory post (April 2026) has products, stock checks, restocking, a 5-minute hold while payment is in progress, and confirm or auto-release, thread-safe; the 2025 campus account is a car-pooling system. Other prompts we saw only in unread search summaries include a reviews system, a Splitwise-style design and an order book with concurrency. A 2024 backend account describes two features for a ride-sharing application.

**What is a single report.** Each domain other than inventory appears once. Any 2-hour figure is unconfirmed. Advice to spend the first 15 to 20 minutes clarifying
assumptions out loud is one candidate's suggestion.

### Sources

- [Meesho SDE-1 Open Campus Interview Experience, GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/meesho-sde-1-open-campus-interview-experience-2025/), page last updated 23 July 2025, read 2026-12-13 (page loaded): a 60-minute machine-coding round on a car-pooling system, judged on class design and clean, runnable code (campus route; not an inventory prompt)
- [Meesho Interview Experience for Software Engineer Backend, GeeksforGeeks](https://www.geeksforgeeks.org/meesho-interview-experience-for-software-engineer-backend/), page last updated 20 October 2024, read 2026-12-13 (page loaded): a dynamic programming round, then a machine-coding round with two ride-sharing features, one of which was not completed; rejected
- [Meesho Machine Coding Round SDE3, inventory management system, interviewexperiences.in](https://interviewexperiences.in/experience/meesho/experience-meesho-machine-coding-round-sde3-inventory-management-system-with-solution), posted 10 April 2026, read 2026-12-13 (page loaded): in-memory inventory service with product add, stock check, restock, a 5-minute stock hold during payment, confirm or auto-release, thread-safe. The page does not state the round's duration
- LeetCode Discuss posts on the Meesho machine-coding round and Backend Developer 1 (Bangalore), seen via search 2026-12-13 ([post](https://leetcode.com/discuss/post/7354123/), page did not load for us, date unconfirmed): round description and advice to clarify assumptions first; treat as unverified
- [Machine Coding Round at Meesho, interviewexperiences.in](https://interviewexperiences.in/experience/meesho/machine-coding-round-at-meesho-my-experience), undated, seen via search 2026-12-13, not read in full: candidate experience

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/meesho-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

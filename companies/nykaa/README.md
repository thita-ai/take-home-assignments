---
company: Nykaa
slug: nykaa
reported_format: "Varies by role: an online HackerRank test (MCQs plus coding) followed by a 1.5-hour machine coding round in one SDE3 report; two or three coding or design rounds for others; a React and Node loop for a full-stack role; DSA then technical rounds for SDET"
time_box: "About 1.5 hours (one machine coding round, live)"
last_reviewed: 2026-12-13
---

# Nykaa take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/nykaa](https://thita.ai/take-home-assignments/nykaa?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Given a cart of lines (sku, brand, category, unit price in paise, quantity) and a set of active offers, compute the best discount.

### Requirements

1. Offer types: percent off a category, fixed amount off a brand above a spend, and buy-two-get-one-free on a sku.
2. Each offer has an id, a priority, and a flag for whether it combines with others.
3. Choose the combination of offers that gives the lowest payable total; a line cannot be discounted twice by non-combinable offers.
4. Output the payable total in paise and the list of applied offers with the saving each.
5. Never produce a negative total, and apply rounding down to the paisa.
6. Tests: two overlapping offers, the combinable case, an empty cart, an offer that cannot apply.

### Stretch goals

- A coupon code with a usage limit per user.
- Explain why a greedy choice is wrong, with a test.
- Complexity analysis of your search for the best combination.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| LLD | An offer interface, small implementations |
| Correctness | Best total, no double discounts |
| Tests | Overlaps and boundaries |
| Extensibility | Adding an offer type touches one place |

### Time box

One and a half hours, to match the reported round, then another hour for stretch goals.

### How to submit to yourself

Run the tests, then add one new offer type and measure how many files you touched.

## How to stand out

1. If given a machine coding round, spend the first ten minutes on entities and interfaces.
2. Show the code running, with a driver, before refining.
3. For senior roles, expect an HLD round with object-oriented class design questions.
4. For full-stack roles, prepare React, JavaScript and Node separately, as that loop is reported to test each.
5. For SDET roles, prepare DSA, SQL and API testing.
6. Use reports as a range, not a rule; most are old or role-specific.
7. Practise a design round for an e-commerce service such as search, cart or orders.

## What candidates report

Nykaa is the Indian beauty and fashion e-commerce company. We found no report of a take-home with a multi-day window. One report describes a timed machine coding round and others describe coding and design interviews. Formats differ by role.

| | |
|---|---|
| Roles | SDE-1, SDE-2, SDE3, SDET, a full-stack SDE II and a data scientist role |
| Stack | Java for the SDE3 test; React, JavaScript and Node for a full-stack report |
| Time box | 1.5 hours for the machine coding round (one report) |
| Deliverable | Working code for a given system |
| How it is graded | Not stated |

**What recurs.** Two to three rounds for most engineers, mixing coding with design. Candidates advise heavy coding practice and some system design practice.

**What is a single report.** The SDE3 machine coding round (undated; unopened): an online HackerRank test with Java MCQs and two coding problems, then a 1.5-hour round to implement an online payment aggregator with multiple gateways. An SDE II frontend and backend loop: a React coding round, JavaScript and React questions, Node questions, system design and HR. A March 2026 SDE-2 report beginning with DSA, and an SDET loop with an online assessment and two technical rounds on DSA and SQL.

**What we could not find.** A take-home, or a second machine coding report.

### Sources

- [LeetCode Discuss: Nykaa SDE3](https://leetcode.com/discuss/interview-experience/4465743), undated, read 2026-12-13 (HTTP 403 on fetch; claim from the search summary only): HackerRank test then a 1.5-hour machine coding round
- [LeetCode Discuss: Nykaa SDE 2 interview experience, March 2026](https://leetcode.com/discuss/post/7773726/nykaa-sde-2-interview-experience-march-2-95st/), March 2026 per its title, read 2026-12-13 (HTTP 403; search summary only): DSA round first
- [LeetCode Discuss: Nykaa SDET, QA automation, two rounds](https://leetcode.com/discuss/post/8604928/nykaa-interview-experience-sdet-qa-autom-r1xh/), undated, read 2026-12-13 (HTTP 403; search summary only): DSA, SQL and API testing
- [Naukri Code360: Nykaa interview experiences](https://www.naukri.com/code360/interview-experiences/nykaa), undated, read 2026-12-13 (HTTP 403; search summary only): older-looking accounts of two or three rounds
- [Glassdoor interview reviews for Nykaa](https://www.glassdoor.com/Interview/Nykaa-Interview-E3950094.htm), SDE II, seen via search, read 2026-12-13 (page not opened, review-specific ID dropped, review date unknown): the full-stack loop as summarised

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/nykaa-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

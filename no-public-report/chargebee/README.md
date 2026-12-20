---
company: Chargebee
slug: chargebee
reported_format: "No public software engineer take-home found; online tests and technical rounds dominate; a third-party guide says assignments are used for select roles"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Chargebee take-home assignment

## Practice assignment

*No public take-home has been reported for Chargebee; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/chargebee](https://thita.ai/take-home-assignments/chargebee?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the core of a subscription billing calculator. Plans have a monthly price; customers subscribe, upgrade, downgrade or cancel mid-cycle. Compute the invoice amount for any date, with proration for plan changes.

### Requirements

1. Prorate by day for upgrades and downgrades, with a documented rounding rule.
2. Credits from downgrades carry to the next invoice.
3. Cancellation takes effect at the end of the cycle or immediately, as chosen.
4. Tests with real calendars (month lengths, leap years) and `NOTES.md` on edge cases.

### Stretch goals

- Trial periods and coupons.
- Usage-based add-ons billed in arrears.
- Idempotent invoice generation: running the billing job twice creates one invoice.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Proration totals are reproducible to the cent |
| Design | Pricing, proration and invoicing separated |
| Tests | Month boundaries and leap years |
| Notes | Edge cases listed, not hidden |

### Time box

Four hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Prepare for the timed online test: coding, SQL and aptitude, 120 minutes in one report.
2. Revise SQL joins, grouping and window functions.
3. Use integer money and a stated rounding rule.
4. Test month-end and leap-year behaviour.
5. Be ready to talk about your projects; a 2026 report describes a manager round on them.
6. Ask for feedback after each round; one candidate says they got it.
7. Confirm with the recruiter whether any assignment applies to your role.

## What candidates report

We found no recent report of a Chargebee take-home for software engineers. Online assessments and live technical rounds are described instead. The one assignment report is from 2018 and is for a different kind of role.

| | |
|---|---|
| Roles | SDE 1, software engineer intern, software engineer |
| Stack | Coding, SQL and aptitude in a 120-minute online test (2024 report) |
| Time box | 120 minutes for the online test |
| Deliverable | Online test answers; later live technical rounds |
| How it is graded | Unknown; one 2026 candidate says every round gave actionable feedback |

A 2018 Glassdoor review (seen via search) describes seven rounds with two assignments: reviewing a company document and a
presentation on improvements, which is not an engineering task. Hyring, a third-party guide published 14 May 2026 and
updated 14 October 2026, says assignments are used for select roles, lists formats from take-homes to case tasks, and
tells you to confirm the format with the recruiter; it dates no specific assignment, so it does not show that engineers
get one. A 2025 intern review describes an online assessment and two technical interviews.

### Sources

- [Hyring: Chargebee interview process](https://hyring.com/jobseeker-toolkit/interview-questions/company/chargebee), read 2026-12-13, published 14 May 2026, updated 14 Oct 2026: assignments for select roles (third-party guide, no dated reports)
- [LeetCode discuss: Chargebee Interview Experience, SDE 1, offer](https://leetcode.com/discuss/post/5321340/chargebee-interview-experience-sde-1-off-2j2u/), read 2026-12-13 (page did not load; claim from a search result; undated): 120-minute online test with coding, SQL and aptitude
- [LeetCode discuss: Chargebee Software Engineer Interview Experience](https://leetcode.com/discuss/interview-experience/8308156), read 2026-12-13 (page did not load; search result only; 2026 per the result): loop with feedback in every round
- [Glassdoor interview reviews for Chargebee, software engineer intern, seen via search, 2025](https://www.glassdoor.ca/Interview/Chargebee-Software-Engineer-Intern-Interview-Questions-EI_IE1015683.0,9_KO10,34.htm), read 2026-12-13 (listing page): online assessment and two technical rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/chargebee-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

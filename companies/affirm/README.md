---
company: Affirm
slug: affirm
reported_format: "Take-home reported in varied forms (React form, Android task, HackerRank recursion problem) with a 24-hour window in one review"
time_box: "24-hour window; about 2.5 hours to 15 hours of effort reported"
last_reviewed: 2026-12-13
---

# Affirm take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/affirm](https://thita.ai/take-home-assignments/affirm?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small library that produces a repayment schedule for a fixed-term instalment loan, then a checker that proves the schedule is consistent. You choose the language. Inputs: principal in cents, annual rate as a decimal, number of monthly payments. Output: a list of payments with the interest part, the principal part and the remaining balance.

### Requirements

1. Use integer cents for money. Show where rounding happens and make the final payment absorb the rounding difference so the balance ends at exactly zero.
2. Support a zero-interest loan (the payment is principal over n, with the remainder on the last payment).
3. Provide `schedule(principal_cents, annual_rate, n)` and `check(schedule)`; the checker verifies the balance never goes negative, principal parts sum to the principal, and each interest part equals the previous balance times the monthly rate, rounded the same way.
4. Reject invalid input (negative principal, n of zero) with a clear error.
5. `README` with the formula, your rounding rule, and three worked examples you verified by hand.

### Stretch goals

- Support an early payoff on month k and recompute the total interest saved.
- Add a weekly or biweekly schedule.
- Write a property test that random inputs always produce a schedule that passes the checker.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Zero final balance, exact sum of principal parts, valid at zero rate |
| Design | Separation of the calculator and the checker; integer money |
| Tests | Zero rate, one payment, very long term, rounding corner cases |
| Communication | Formula and rounding rule explained so a reviewer can reproduce a row |

### Time box

Four hours. If you were told 24 hours, still stay near four.

### How to submit to yourself

There is no starter for this company. Write your own tests in your language's standard framework. Self-check list:

- principal 100000 cents, 12 payments, rate 0: twelve payments that sum to 100000 with the last absorbing the remainder;
- a one-payment loan pays back principal plus one month of interest;
- the checker rejects a schedule whose balance goes negative or whose parts do not sum;
- a random test of a thousand cases passes `check`.

## How to stand out

1. Ask whether the task is a take-home or a live call. Reviews say some candidates were offered a choice, so find out and pick deliberately.
2. Treat a 24-hour window as a deadline, not a spec for effort. Note your hours in the README.
3. Build a checker as well as a solution. A tool that proves your own output consistent reads as engineering maturity.
4. Handle money with integers and say so.
5. If the task is frontend, validation and accessible error messages show care that a quick implementation does not.
6. Prepare for the review at the start of the onsite: pick your two most debatable decisions and be ready to defend them.
7. Write notes on what you cut. One reviewer spent about 15 hours aiming for well-tested code; do not copy that, but do show tests.

## What candidates report

Glassdoor reviews describe several different Affirm take-homes, depending on role and year: a React form with validation, an Android API task and a HackerRank recursion problem. Some candidates were offered a choice between a take-home and a live call.

| | |
|---|---|
| Roles | Frontend, Android and general software engineer reviews |
| Stack | React; Android with Retrofit and RxJava (older reviews); others unspecified |
| Time box | 24-hour window in one review; effort from about 2.5 hours to about 15 hours |
| Deliverable | Working code, sometimes reviewed at the start of the onsite |
| How it is graded | Not published; one reviewer aimed for well-tested code, another says onsite began with a review of the take-home |

**What recurs.** Several reviews place a take-home before the onsite and describe an onsite that begins with a review of it, followed by behavioural and system design interviews. Some say a live coding session followed anyway.

**What is one report.** A React form with validation and a polished interface; an Android task using Retrofit and RxJava; a HackerRank problem on summing revenue across shop branches with recursion; a 24-hour deadline; a choice between a take-home and a live call. Candidate sentiment varies, from reasonable to a waste of time after a rejection with no feedback. Reviews are dated and may not reflect the present.

### Sources

- [Glassdoor interview listing for Affirm, Glassdoor](https://www.glassdoor.com/Interview/Affirm-Interview-E823564.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): take-home forms and onsite review; assignment details; time and format

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/affirm-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

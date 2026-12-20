---
company: Capital One
slug: capital-one
reported_format: "A CodeSignal online assessment (one report calls it a take-home to finish within two weeks), then a Power Day of several interviews that includes a case study"
time_box: "CodeSignal reported at 70 to 90 minutes; Power Day reported as about four hours"
last_reviewed: 2026-12-13
---

# Capital One take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/capital-one](https://thita.ai/take-home-assignments/capital-one?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a credit card statement engine. Given a stream of transactions (purchases, payments, refunds, fees) and an annual percentage rate, produce a monthly statement with the closing balance, the interest charged, the minimum payment due and a category breakdown of purchases.

### Requirements

1. Money in integer cents; the rate is a decimal string like `19.99`; use integer arithmetic for interest, with an explicit rounding rule stated in your notes.
2. Daily interest on the running balance, compounded as you document: interest for the cycle is the sum of each day's balance times the daily rate.
3. Minimum payment is the greater of a fixed floor and a percentage of the closing balance plus the month's interest, capped at the balance. Make the numbers configurable.
4. A refund reduces the balance and the category it refers to, never below zero in that category.
5. Transactions may arrive out of order within a cycle; the statement is the same either way.
6. Tests with hand-computed expected values for a small month and one property test that shuffles the input.

### Stretch goals

- Promotional rate periods, such as zero percent for a number of months.
- Late-payment fee when the minimum is not paid by the due date, with a fake clock.
- A plain-text statement renderer.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Hand-checked numbers match; order of input does not change output |
| Money handling | Integer cents and a documented rounding rule |
| Design | Policy (rates, floors) is data; calculation is a pure function |
| Tests | A worked example, refunds, shuffled input |
| Communication | A short note showing one statement computed by hand |

### Time box

Three hours. Then rehearse a ten-minute spoken walk through your assumptions, which doubles as case-style practice.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask which assessment platform and time limit apply, as reports differ on length and on the deadline to finish.
2. Do the assessment in one sitting, as it is timed once started, and start only when you have the full block.
3. For the case study, practise thinking aloud with simple arithmetic and clarifying questions before computing.
4. Use integers for money and state your rounding rule.
5. Prepare a behavioral story for each of ownership, conflict and a failure.
6. If system design appears at your level, review the basics of a payments or ledger flow.

## What candidates report

For Capital One the reported "take-home" is an online CodeSignal assessment you complete in your own time, followed by a multi-interview day that includes a case study. Details vary by role and year. This page keeps those separate and gives an original practice task on a credit card statement engine.

| | |
|---|---|
| Roles | Software engineers at several levels, including senior (Glassdoor, interviewing.io) |
| Stack | CodeSignal for the assessment; language of your choice is typical on such platforms, confirm with your invitation |
| Time box | One guide says three questions in 1.5 hours; one candidate says four questions in 70 minutes, to be done within two weeks of the invite |
| Deliverable | Solved questions on the platform |
| How it is graded | Unknown for the assessment; the case study is described as judged on how you reason aloud |

An interviewing.io guide describes the CodeSignal assessment as three algorithm and data structure questions, one easy, one medium and one hard, in 1.5 hours. A Glassdoor candidate calls it a take-home technical assessment of four questions in 70 minutes that you must complete within two weeks. After that comes the Power Day: reports range from three to four interviews, commonly a case study, a technical round and a behavioral round, sometimes with system design, taking about four hours with a break. For the case study, candidates say you cannot really prepare, to ask many clarifying questions and to keep talking through your reasoning; one says it used basic math. Search snippets only.

### Sources

- [Capital One interview questions, interviewing.io](https://interviewing.io/capital-one-interview-questions), page titled 2024 (the loaded page says "Interview Process & Questions in 2024"), read seen via search 2026-12-13 (snippet only): CodeSignal assessment of three questions in 1.5 hours; Power Day structure
- [Glassdoor interview listing for Capital One, Glassdoor](https://www.glassdoor.com/Interview/Capital-One-Interview-Questions-E3736.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): a take-home style CodeSignal of four questions in 70 minutes within two weeks, according to the search summary of the Capital One pages it returned; Power Day with case study, technical and behavioral interviews

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/capital-one-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

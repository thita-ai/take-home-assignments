---
company: Mastercard
slug: mastercard
reported_format: "No take-home found. Candidates report a timed online coding test as the usual first step: HackerRank (about two hours in one report), a 10 to 15 question mix of two DSA problems and multiple choice, or a 45-minute CodeSignal session"
time_box: "45 minutes to two hours for the online tests reported"
last_reviewed: 2026-12-13
---

# Mastercard take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/mastercard](https://thita.ai/take-home-assignments/mastercard?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Given a stream of card transaction records as JSON lines, produce for each one a decision: approve, decline or review. Cards are identified by a masked number string. Decisions follow a small, ordered set of rules.

### Requirements

1. Parse JSON lines with fields for card, amount in minor units, currency, merchant category, country and timestamp. Malformed lines are reported with their line number and skipped.
2. Validate the card number with the Luhn check; fail means decline with a reason code.
3. Velocity rule: more than N approved transactions for one card within a sliding window of M seconds sends the next one to review.
4. Country rule: a transaction in a different country within K minutes of the last one for that card goes to review.
5. A per-card daily spending cap in each currency; exceeding it declines.
6. Output one decision per input line, in input order, each with the rule that decided it. Rules run in a documented order.
7. Tests for each rule, boundary timestamps and a malformed line.

### Stretch goals

- Rule configuration from a JSON file, validated on load.
- A summary report: counts per decision and per reason.
- Process out-of-order timestamps within a small tolerance.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Luhn, windows and caps right at the boundaries |
| Data structures | Per-card deques or similar keep sliding windows cheap |
| Robustness | Bad input never stops the run |
| Tests | Boundary timestamps, rule order, malformed lines |
| Notes | States how it would scale and where money handling needs care |

### Time box

Two hours, to match the longest online test reported.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask the format early: HackerRank, CodeSignal and mixed tests are all reported.
2. In the online test, read all questions first, solve the sure points, then return; multiple choice may sit beside coding.
3. Practise sliding windows, stacks, and string and JSON parsing; those themes appear in reports.
4. For later rounds, refresh Java, object-oriented design and unit testing, which reviewers mention.
5. Use integers for money and say why.
6. Keep a short system-design story ready for a payments flow: what is authorised, what is retried, what is reconciled later.

## What candidates report

We found no public report of a take-home project at Mastercard. The reports describe timed online tests, then technical rounds on Java and object-oriented design. This page reports those plainly and offers an original practice task in the payments domain: validating and screening a stream of card transactions.

| | |
|---|---|
| Roles | Software engineers in several countries, including Dublin (Glassdoor) |
| Stack | Language of your choice in a CodeSignal report; Java, Spring and testing in later rounds |
| Time box | About two hours (HackerRank, Dublin report); 45 minutes (CodeSignal report) |
| Deliverable | Solved coding problems, sometimes with multiple choice |
| How it is graded | Unknown |

A Dublin candidate describes a two-hour timed HackerRank challenge as the first round. Another recalls a test of about ten to fifteen questions, the first two on data structures and algorithms and the rest multiple choice. A third describes a 45-minute CodeSignal session in which candidates choose a language. Reported topics include a stack-based problem and a string and JSON task rated easy to medium. Later rounds are described as Java and object-oriented design, with some candidates reporting system design. One reviewer says they did not ask LeetCode-style questions; another suggests practising the Blind 75 list. These are anonymous, from different offices and years.

### Sources

Note: Glassdoor returned HTTP 403, so Glassdoor claims come from search snippets we could not open in full. We do not link individual reviews because we could not confirm which one holds which claim; Glassdoor is cited as interview listings, seen via search in December 2026. Review dates are given where a snippet showed one and are otherwise undated.

- [Glassdoor interview listing for Mastercard, Glassdoor](https://www.glassdoor.com/Interview/Mastercard-Interview-Questions-E3677.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): timed HackerRank challenge as first round (two-hour HackerRank, Dublin); CodeSignal session with a choice of language (CodeSignal, 45 minutes); two DSA questions plus multiple choice (mixed DSA and multiple choice)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/mastercard-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

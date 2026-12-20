---
company: Visa
slug: visa
reported_format: "No take-home found; standard reported step is a timed CodeSignal assessment"
time_box: "about 70 minutes, 4 problems (one guide)"
last_reviewed: 2026-12-13
---

# Visa take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/visa](https://thita.ai/take-home-assignments/visa?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a function that validates card numbers and groups them by network. Given a list of card-number strings (digits, possibly with spaces or dashes), return for each its cleaned digits, whether it passes the Luhn checksum, and a guessed network from the leading digits and length (use the simple, documented prefix rules you choose and state them). Then write a function that finds, in a stream of (card, amount) transactions, any card with three or more transactions within 60 seconds.

### Requirements

1. Strip spaces and dashes; reject non-digit characters with a clear result.
2. Luhn is implemented from the definition, with tests including known-good and known-bad numbers you build yourself.
3. The velocity check runs in one pass with bounded memory per card.
4. `NOTES.md`: why you do not log or print full card numbers, and what you would do instead.

### Stretch goals

- Mask all but the last four digits in any output.
- Handle out-of-order timestamps within a small tolerance.
- A property test that appending a correct check digit always passes.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Checksum and window logic are exact |
| Safety | Sensitive data handled deliberately |
| Efficiency | One pass, bounded memory |
| Communication | Notes explain handling of sensitive data |

### Time box

Two hours; a real assessment is about 70 minutes for four problems, so also time yourself on four smaller problems.

### How to submit to yourself

Write unit tests with fabricated test numbers only, never real card data.

## How to stand out

1. Practise four problems in 70 minutes: solve the easy ones fast and bank the points.
2. Test edge cases before submitting: empty input, single element, maximum size.
3. Pace by difficulty rather than order.
4. Use the language you can write most quickly.
5. In final-round domain interviews, be ready to talk about payments concepts such as authorisation and fraud.
6. Never use real card data in practice material.
7. Check whether your assessment is proctored and set up the room and camera in advance.

## What candidates report

We found no evidence of a project take-home at Visa Inc. (the payments company). The reported first technical step is a timed online coding assessment, usually CodeSignal. One older guide (Prepfully, labelled updated 2023) says it may be administered in a take-home style, meaning you sit it alone on your own time; the Aced guide describes it as a timed assessment instead. Confidence is medium that a timed CodeSignal test, not a project, is the usual first step: the readable Aced guide is recent (2026) but third-party, undated and says "last updated" only in relative terms, and no official Visa page describes the process.

| | |
|---|---|
| Roles | Software engineer |
| Stack | Language of your choice on the assessment platform (not stated officially) |
| Time box | About 70 minutes |
| Deliverable | Solutions to four data-structures-and-algorithms problems, easy to hard, average medium (Aced guide) |
| How it is graded | Not published; one report mentions a proctored HackerRank test instead |

The Aced guide describes a recruiter screen of about 30 minutes, the CodeSignal test, and a final round of three 45-minute interviews, two focused on the domain and one behavioural, over four to six weeks. The Prepfully guide (updated 2023) says the assessment may also be given as a take-home, gives no duration, and is inconsistent about the platform (CodeSignal in one place, HackerRank in another).

### Sources

- [Visa interview process (Aced)](https://www.aced.io/blog/visa-interview-process), read 2026-12-13, undated (the page said "last updated 2 months ago" and carries a 2026 footer): recruiter screen, a 70-minute CodeSignal challenge with four data-structures-and-algorithms problems of average medium difficulty, final round structure; it does not describe the test as a take-home
- [Visa software engineer interview guide (Prepfully)](https://prepfully.com/interview-guides/visa-software-engineer), read 2026-12-13, labelled updated 2023: CodeSignal (and, elsewhere in the page, HackerRank), "may also be administered as a take-home assignment", no duration given

Also seen via search and not opened, so no links: a 1point3acres post on a Visa CodeSignal assessment (undated) and Glassdoor interview reviews for Visa Inc. (undated in our snippets) that mention assessments.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/visa-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

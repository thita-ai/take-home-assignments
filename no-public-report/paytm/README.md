---
company: Paytm
slug: paytm
reported_format: "No public take-home report; timed online coding tests (HackerRank, Mettl) and machine coding rounds for frontend roles"
time_box: "unknown for take-homes; campus tests of about 1 hour reported"
last_reviewed: 2026-12-13
---

# Paytm take-home assignment

## Practice assignment

*No public take-home has been reported for Paytm; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/paytm](https://thita.ai/take-home-assignments/paytm?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Design and build, in about three hours, an in-memory wallet service with a clean API: create a wallet, top up, pay another wallet, and list a wallet's transactions. It should be easy to extend and easy to test. Use any language; the focus is on structure, correctness and tests, as in machine coding rounds.

### Requirements

1. Money in integer paise. Reject non-positive amounts and unknown wallets with specific errors.
2. `pay(from, to, amount, request_id)` is atomic and idempotent: repeating the same `request_id` returns the original result and does not move money twice.
3. Transactions are listed newest first with a stable order for equal timestamps; support a `limit`.
4. A wallet cannot go below zero; the failed attempt is not recorded as a transaction but is observable (a counter or an error log).
5. A `README` with a class diagram in text, how to run tests, and one extension you would make first.

### Stretch goals

- Add a daily spending limit per wallet using an injected clock.
- Add a reversal that is itself idempotent and cannot reverse twice.
- Make the store pluggable and show an implementation backed by a file.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Atomic, idempotent payments; no negative balance |
| Design | Small classes with one job; pluggable storage |
| Tests | Concurrency-safe in design even if single-threaded; retries, failures, ordering |
| Communication | README that makes the next change obvious |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- two identical `pay` calls with the same `request_id` move money once;
- a payment larger than the balance fails and leaves both balances unchanged;
- transactions come back newest first and the limit is honoured;
- amounts such as 0 and -5 are rejected;
- you can add a new transaction type without editing existing ones.

## How to stand out

1. Find out which stage you are in. Reports describe timed online tests, machine coding for frontend roles and design rounds; they need different preparation.
2. In a machine coding round, structure counts. Keep classes small, name things well and avoid one giant function.
3. Make payment operations idempotent and say so. It is the standard concern in a payments setting.
4. Write tests as you go and run them before you submit.
5. Know Java collections and concurrency basics if the role is Java; reports mention Java and design in a techno-managerial round.
6. For frontend roles, practise small React components with state and list rendering within an hour.
7. Prepare to explain your design aloud, since later rounds in the reports are conversations about it.

## What candidates report

We found no public reports of a long take-home assignment at Paytm as of Dec 2026. Reports describe timed online coding tests and, for frontend roles, machine coding rounds. The practice assignment is generic and labelled as such.

| | |
|---|---|
| Roles | Software engineer, senior engineer and frontend candidates in reports |
| Stack | Java and DSA for general roles; React for the frontend machine coding rounds |
| Time box | About one hour for a campus online test; others unspecified |
| Deliverable | Solutions on an online platform; small components for machine coding |
| How it is graded | Unknown |

**What is reported.** One 2022 senior candidate says HR sent a HackerRank link and called it the machine coding round. A Glassdoor review of a frontend loop describes two React machine coding problems building small components with state handling. A campus candidate describes a Mettl test with two questions in one hour. Other reports describe an online coding round, two technical rounds on a shared document, and a techno-managerial round on Java and design.

**What is not reported.** A multi-hour take-home, its brief or its grading. Reports range from 2020 to 2026 and vary by team.

### Sources

- [Paytm interview experience (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/paytm-one97-communications-limited/paytm-interview-experience-mar-2022-exp-0-2-years-2), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): HackerRank test described as the machine coding round
- [Glassdoor interview reviews for Paytm](https://www.glassdoor.ca/Interview/Paytm-Interview-E1159356.htm), seen via search snippets 2026-12-13, individual reviews undated: frontend machine coding in React
- [LeetCode Discuss posts for Paytm](https://leetcode.com/discuss/interview-experience?query=Paytm), seen via search snippets 2026-12-13, specific post not re-confirmed (review date undated; listing page linked, not the post): round-by-round account (post: PAYTM SDE-2 (LeetCode discuss))

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/paytm-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

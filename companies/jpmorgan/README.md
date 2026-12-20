---
company: JPMorgan
slug: jpmorgan
reported_format: "No take-home found; reports describe a timed HackerRank assessment (about 60 minutes, two or three problems), phone screens and a Superday"
time_box: "about 60 minutes for the online assessment (reports)"
last_reviewed: 2026-12-13
---

# JPMorgan take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/jpmorgan](https://thita.ai/take-home-assignments/jpmorgan?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Practise a 60-minute, two-problem set. Problem one: given account transactions `(account, day, amount)` where negative is a debit, return the accounts whose balance went below zero at any point, in order of first overdraft. Problem two: given a string of brackets and numbers like `3[a2[c]]`, expand it. Any language.

### Requirements

1. Both solutions pass your own tests within 60 minutes.
2. State complexity for each in comments.
3. Handle empty input, a single transaction, ties on the same day (credits before debits) and nested repetition up to depth ten.
4. Use integer cents for money.
5. After the hour, write what you would improve, and what the first failing test was.

### Stretch goals

- Solve problem two without recursion, using a stack.
- Add a randomised test for problem one against a brute force.
- Make problem one stream through a generator with bounded memory.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Both pass, including edge cases |
| Efficiency | Linear time for both |
| Tests | Written by you in the hour |
| Communication | Honest post-mortem |

### Time box

Sixty minutes, then fifteen for notes.

### How to submit to yourself

There is no starter, since the reported assessment is platform-based. Set a timer. Self-check list:

- a credit and a debit on the same day: the balance never dips below zero if the credit is applied first;
- `3[a2[c]]` expands to `accaccacc`;
- an empty string returns an empty string;
- your notes name the data structure you used for each.

## How to stand out

1. Ask which assessment applies. Code for Good, internship and experienced hire loops differ.
2. Use the platform's sample test before the real one.
3. Allocate time: with 60 minutes and two or three problems you have about twenty minutes each.
4. Practise explaining one project from your resume in two minutes; a live screen reportedly includes that conversation.
5. Prepare for the Superday: several back-to-back interviews, and stamina matters.
6. Keep edge cases in a checklist: empty, one element, duplicates, maximum size.
7. Do not rely on leaked questions; build speed on patterns.

## What candidates report

We found no take-home for JPMorgan software engineers. The commonly reported first step is a timed HackerRank assessment, and one Code for Good report mentions the same platform. The practice assignment is a generic timed set.

| | |
|---|---|
| Roles | Software engineer, intern, new graduate and Code for Good participant reports |
| Stack | Language of your choice on the platform |
| Time box | About 60 minutes with two or three problems (reports) |
| Deliverable | Auto-graded code submissions, then interviews that may discuss your resume projects |
| How it is graded | Test cases on the platform; later rounds are conversations |

**What is reported.** A 2025 Glassdoor review says the HackerRank assessment was part of the Code for Good program, with two relatively easy questions followed by a behavioural interview. Other candidates report 60 minutes with two or three problems, some at easy level and some at medium. A guide describes a HackerRank assessment, one or two phone screens and a final round called a Superday, with a live screen that includes a conversation about a project on your resume.

**Not found.** A take-home assignment. A 2020 LeetCode post titled WePay coding challenge (JP Morgan) is about a different acquired company.

### Sources

- [JPMorgan Chase interview guide 2026 (TechInterview)](https://www.techinterview.org/companies/jpmorgan/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): stage outline for engineers and strats
- [JPMorgan OA questions (DEV Community)](https://dev.to/net_programhelp_e160eef28/jp-morgan-oa-questions-hackerrank-online-assessment-experience-solutions-979), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): candidate account of the HackerRank OA
- [Glassdoor interview reviews for JPMorgan](https://www.glassdoor.co.uk/Interview/J-P-Morgan-Interview-E145.htm), seen via search snippets 2026-12-13, individual reviews undated: assessment and rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/jpmorgan-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

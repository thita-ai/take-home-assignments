---
company: American Express
slug: american-express
reported_format: "Coding assessment (Codility or HackerRank) for most reports; one 2020 report describes a take-home coding assignment followed by an interview that walks through your code"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# American Express take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/american-express](https://thita.ai/take-home-assignments/american-express?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a transaction screening module for a card processor. Given a stream of transactions (card, amount, merchant category, country, time), apply configurable rules and return an approve, review or decline decision with the reasons.

### Requirements

1. Rules: amount over a limit, a country change within a short window, and more than N transactions in a window.
2. Each rule is a small object with a name; decisions list every rule that fired.
3. Deterministic with an injectable clock; rules configurable without code changes (a dict or JSON).
4. Tests and `NOTES.md` on how you would tune rules and measure false positives.

### Stretch goals

- Per-merchant-category limits.
- A rule that learns a card's typical amount from history.
- A replay report showing how many transactions each rule would have flagged.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Rules fire exactly when specified, window edges tested |
| Design | Rules pluggable, engine small |
| Tests | Boundary and ordering cases |
| Explainability | Every decision lists its reasons |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Prepare to walk through your code: the one reported take-home ended in an interview that does exactly that.
2. Be able to name the complexity of every function you wrote and one way to optimise it.
3. Make decisions explainable; a payments reviewer wants to know why.
4. Test window boundaries precisely.
5. If a platform test comes first, practise Codility- or HackerRank-style problems under a timer.
6. Know basic Java and Spring Boot if the role mentions them; recent reports do.
7. For full-stack roles, practise building a small React component with clear requirements.

## What candidates report

Reviewers describe a coding test early in the American Express process. Only one report we found (June 2020, one office) describes a true take-home with a code walk-through. Platform and format vary by role, office and year, and we found no American Express page describing it.

| | |
|---|---|
| Roles | Software engineer II, full-stack, entry-level and mid-level roles |
| Stack | Two JavaScript questions and one Java question in a 2021 New York full-stack report; Spring Boot and merge sort in recent reports |
| Time box | Unknown |
| Deliverable | Solutions to coding problems on a platform; in the 2020 report, a take-home then a code walk-through |
| How it is graded | One report: the final interview covers your approach and how to optimise it |

A Taro report dated 1 June 2020 (Software Engineer II, Sunrise, Florida; single account, offer accepted) lists an HR
screen, a technical round, a take-home coding assignment and a final interview that went through the submitted code, the
reasoning behind it and how to optimise it. Glassdoor reviewers (seen via search, undated in our notes) describe Codility
or HackerRank assessments followed by an interview that reviews the problems you solved. A 2021 full-stack candidate got
three questions and then a React component task with a senior engineer. Reviews from 2025 and 2026 mention HackerRank tests
and a hiring manager video interview. Only the 2020 report involves a take-home; the rest are timed platform tests.

### Sources

- [Taro: American Express software engineer II, Sunrise FL, 1 June 2020](https://www.jointaro.com/interviews/companies/american-express/experiences/software-engineer-ii-sunrise-fl-june-1-2020-accepted-offer-positive-025d503a), read 2026-12-13 (page blocked our fetch; the details come from a search result describing it; dated 1 Jun 2020): take-home followed by a code walk-through
- [Glassdoor interview listing for American Express, Glassdoor](https://www.glassdoor.com/Interview/American-Express-Interview-Questions-E35.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): Codility or HackerRank stage, technical interview reviews the problems (software engineer); HackerRank and Spring Boot mentions (software engineer; recent reports, undated)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/american-express-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

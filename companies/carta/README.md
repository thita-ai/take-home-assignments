---
company: Carta
slug: carta
reported_format: "Take-home that most often involves parsing a CSV or similar file, graded on object-oriented design, tests and readability, then discussed in a follow-up round"
time_box: "Recruiter quote of 2 to 4 hours; some accounts say about 2, several say it takes longer (2019 to 2025 reports)"
last_reviewed: 2026-12-13
---

# Carta take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/carta](https://thita.ai/take-home-assignments/carta?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small Python library, `shipping`, that quotes the price of sending a parcel. A parcel has a weight in grams, three dimensions in centimetres and a destination zone (1, 2 or 3). A `Carrier` has rate rules and returns a quote in whole pence. Two carriers are required:

- **Standard**: a base price per zone plus a price per started 500 g.
- **Express**: a flat price per zone, but it refuses parcels over 10 kg or with any side over 80 cm by raising a clear error.

`best_quote(parcel, carriers)` returns the cheapest quote that is allowed, with the carrier name, and raises if nobody can carry the parcel. Invent the prices; state them in your README.

### Requirements

1. Domain objects (`Parcel`, `Quote`, carriers), not loose dictionaries. Reject a parcel with a non-positive weight or dimension, with a message that names the field.
2. Each carrier's pricing is tested at the boundaries: exactly 500 g, 501 g, exactly 10 kg, 10 kg and 1 g.
3. `best_quote` ties break by carrier name.
4. Unit tests, a README with one command to run them, and a design note.

### Stretch goals

- Add a third carrier and a "fuel surcharge" that applies to any carrier, without editing `best_quote`. Explain which class or function you did not have to touch.
- Add a pluggable surcharge rule (remote area, oversize) and show two carriers using it.
- Write "How I would load carrier prices from a file" in the design note: where it would plug in, not an implementation.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Boundary pricing right; whole pence, no float drift |
| Design | A carrier abstraction; `best_quote` does not know individual carriers; surcharges composable |
| Readability | Small functions with names from the domain |
| Tests | Boundaries plus a bad-input test and a no-carrier-can-carry test |
| Communication | A README and a design note that discuss trade-offs and what you cut |

### Time box

Three to four hours. Carta reports range from about two hours to four or more, so decide what you will cut before you start.

### How to submit to yourself

Run your tests, then ask a friend to add a fourth carrier without reading your code. If they can, your design held.

## How to stand out

1. Treat the follow-up as part of the assignment. Write down, in the README, how you would add a new input type or a new rule.
2. Name the domain objects after the domain: parcel, carrier, quote, surcharge.
3. Put money-like rules (whole pence, rounding) in one place and test them.
4. Make bad rows fail loudly with the row number, not silently.
5. Show abstraction only where it earns its place; a reviewer can tell over-engineering from design.
6. Document your assumptions about ambiguous rules instead of guessing quietly.
7. Keep the commit history readable: tests with the code they cover.

## What candidates report

This page is about Carta, the equity-management company. It is not about Kin + Carta, a separate consultancy whose reviews appear in the same
searches; we excluded those. Several anonymous reviews (Glassdoor, Taro and Blind, 2019 to 2025) describe a file-parsing take-home with a strong focus on code quality.
We found no official description.

| | |
|---|---|
| Roles | Software engineer and senior software engineer |
| Stack | Not stated in the snippets we saw |
| Time box | A recruiter quote of 2 to 4 hours; about 1.5 to 2 hours in a Blind comment and a 2021 Taro account; one 2025 review says the 2-hour guidance is wrong; one says a couple of hours for minimum effort or about 8 for a solid one |
| Deliverable | A working program, typically parsing a CSV or file, with unit tests and a README |
| How it is graded | One review says code quality, object-oriented design and readability; another says clean, documented code |

**What recurs.** A file or CSV parsing task, a request for abstraction, unit tests and a README, and a follow-up discussion in which you may be asked how
you would extend the project, for example to handle more file types. After that, reviewers describe system design, behavioural or live coding rounds.

**What is a single report.** One reviewer called the task an object-oriented design problem rather than a parsing one. The statement that the process is
"like FAANG" is an opinion from one reviewer. Several reviewers say they received no feedback after submitting.

### Sources

Glassdoor listings refused our fetcher on 2026-12-13 and Taro and Blind pages were not opened, so claims come from search-result summaries; no individual review was read in full.

- [Glassdoor interview listing for Carta, Glassdoor](https://www.glassdoor.com/Interview/Carta-Software-Engineer-Interview-Questions-EI_IE1880027.0,5_KO6,23.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): CSV parsing take-home, code quality focus (software engineer); 2 to 4 hour guidance, abstraction, tests, README (senior software engineer); follow-up on extending to multiple file types; no-feedback complaints; one 2025 review disputes the 2-hour estimate (India: Carta software engineer)
- [Taro: Carta interview experiences, seen via search, 2019 to 2023](https://www.jointaro.com/interviews/companies/carta/), read 2026-12-13 (not opened; dates from listing titles: Sep 2019, Oct 2021, Mar 2022, Jul 2023, Sep 2023): take-home with CSV processing followed by a phone interview or review, about 2 hours in one 2021 account
- [Blind: Carta interviewing process, take-home project, seen via search, undated](https://www.teamblind.com/post/cartas-interviewing-process-take-home-project-sdfqlzke), read 2026-12-13 (not opened; search summary only): parse a file, about 1.5 to 2 hours, reviewers want clean code, tests and logging

Strongest evidence is a mix of 2019 to 2025 anonymous reports across roles, none of them official.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/carta-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

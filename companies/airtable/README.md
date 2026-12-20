---
company: Airtable
slug: airtable
reported_format: "Take-home after a recruiter call, reviewed during the onsite; three candidate reports from 2019 to 2021 and a 2026 third-party guide"
time_box: "about 4 hours suggested in the 2021 reports (actual 5 to 8 or more); a 2026 guide says 6 hours over one week"
last_reviewed: 2026-12-13
---

# Airtable take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/airtable](https://thita.ai/take-home-assignments/airtable?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a tiny formula engine for a table of records. Cells hold numbers, text, or formulas such as `{Price} * {Qty}` that refer to other fields in the same record by name. Evaluate a table and return the computed values. Formulas may refer to other formula fields, so order matters, and loops must be detected.

### Requirements

1. Field references resolve by name; unknown names produce a clear error value instead of a crash.
2. Formulas can reference other formula fields; evaluate in dependency order.
3. A cycle marks every field in it with an error rather than hanging.
4. `+`, `-`, `*`, `/` and parentheses; division by zero yields an error value.
5. A short `README` covering design choices, what you would do next, and how you checked quality.

### Stretch goals

- Cross-table lookups.
- Recompute only what changed when a single cell is edited, and show it with a counter.
- Escaping rules for field names containing spaces and braces.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Precedence, dependency order and cycles are right |
| Design | Parser, dependency graph and evaluator are separable |
| Polish | Errors are values users can read |
| Writing | The document explains decisions, next iterations and quality approach |

### Time box

Four hours, the figure the 2021 reports say was suggested (a 2026 guide says six). Stop there even if reports say people ran over.

### How to submit to yourself

Write unit tests for each requirement, then reread your document as the reviewer who will ask about it in a code review.

## How to stand out

1. Write the document the reports mention, covering how it works, next iterations and your approach to quality; it is part of the deliverable.
2. Respect the time suggestion and say what you cut.
3. Prefer a small, tested core to a wide, shaky one.
4. Handle errors as first-class values.
5. Prepare to defend each file in a code review at the onsite.
6. Know the surrounding rounds: systems design, a JavaScript debugging session, a laptop coding round.
7. If the design mock is provided, match it closely before adding anything.

## What candidates report

The take-home appears repeatedly across candidate reports: a project after a recruiter call, reviewed with an engineer during the onsite. The three candidate reports we could read are dated December 2019, February 2021 and April 2021, so they are more than two years old, and a 2026 third-party guide gives a different time box. None is official. Confidence is low: the strongest candidate sources are more than two years old (2019 to 2021) and the only recent one is an undated third-party guide, so the take-home probably still exists but its current length and content are unverified.

| | |
|---|---|
| Roles | Software engineer (front-end track in the fullest report), SDET and mobile in snippet-only mentions |
| Stack | Front end: building a charting library from scratch; SDET: a Cypress and JavaScript automation task (snippet); iOS for mobile (snippet) |
| Time box | Suggested about 4 hours and not proctored (2021 reports); actual effort 5 hours (December 2019), about 8 without finishing (February 2021), 6 or more (April 2021); a 2026 guide says a six-hour challenge with one week to complete |
| Deliverable | Working code, provided design mock and media assets, plus a written document on how it works, next iterations and code-quality approach (front-end report) |
| How it is graded | Not described; the onsite includes a review of the take-home |

The December 2019 report describes six onsite interviews: algorithms and design, two systems design, a real-world coding round on a laptop in a language of choice, a JavaScript debugging session and the take-home review, ending in an offer. The February 2021 report was negative and mentions no feedback. A third report (April 2021) was told to allow around four hours, took six or more, and had no offer. A 2026 aced.io guide, updated "3 days ago" with no calendar date, says Airtable "asks you to fill out a six-hour coding challenge problem that you have one week to complete" and compensates candidates for it, which differs from the four-hour suggestion in the 2021 reports. Compensation in the reports themselves is anecdotal: a $200 gift card in the 2019 one, and a Blind snippet mentioning a payment that we could not verify. All of the candidate reports are more than two years old, so check your invitation.

### Sources

- [Airtable SWE take-home that took roughly eight hours (PracHub)](https://prachub.com/interview-experiences/airtable-software-engineer-take-home-assignment-that-took-roughly-eight-hours-461a2c3ff5), read 2026-12-13, experience reported February 2021 (PracHub published 2026-09-17): front-end charting take-home, about 4 hours suggested, about 8 spent, written documentation required
- [Airtable SWE five-hour assignment and six-interview onsite (PracHub)](https://prachub.com/interview-experiences/airtable-software-engineer-interview-five-hour-assignment-and-six-interview-onsite-1ad398ff91), read 2026-12-13, experience reported December 2019 (published 2026-09-17): about 5 hours, $200 gift card, six-interview onsite including a review of the take-home
- [Airtable SWE take-home that took six hours or more (PracHub)](https://prachub.com/interview-experiences/airtable-software-engineer-take-home-that-took-six-hours-or-more-bcb2aefec0), read 2026-12-13, experience reported April 2021 (published 2026-09-17): told to allow around four hours, took six or more; onsite included a code review; no offer
- [Airtable product engineer interview guide (aced.io, formerly Exponent)](https://www.aced.io/guides/airtable-product-engineer-interview), read 2026-12-13, "updated 3 days ago", no calendar date: six-hour coding challenge with one week to complete, compensated; third-party guide
- [Airtable SWE interview process (Blind company page)](https://www.teamblind.com/company/Airtable), seen via search snippet, undated, read 2026-12-13: a thread on the process is listed and a payment is mentioned; its content is unconfirmed
- [Rewriting our database in Rust (Airtable engineering)](https://medium.com/airtable-eng/rewriting-our-database-in-rust-f64e37a482ef), seen via search snippet only (page returned HTTP 403), undated, read 2026-12-13: TypeScript on Node, a Rust database, realtime diffs to clients
- [Migrating a million lines of code to TypeScript (Airtable engineering)](https://medium.com/airtable-eng/the-continual-evolution-of-airtables-codebase-migrating-a-million-lines-of-code-to-typescript-612c008baf5c), seen via search snippet only, October 2019 per the snippet, read 2026-12-13: TypeScript migration

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/airtable-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

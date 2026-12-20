---
company: Zoho
slug: zoho
reported_format: "No take-home reported; a one-or-two-day process with an aptitude and C test, a coding round, a live advanced programming round (build a small application), a technical interview and HR"
time_box: "unknown for the take-home (none found); written test 60 to 75 minutes and coding round 90 minutes to 3 hours per one undated guide"
last_reviewed: 2026-12-13
---

# Zoho take-home assignment

## Practice assignment

*No public take-home has been reported for Zoho; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/zoho](https://thita.ai/take-home-assignments/zoho?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small spreadsheet engine. Cells hold numbers, text or formulas such as `=A1+B2*2` or `=SUM(A1:A3)`. Evaluating a cell evaluates the cells it refers to; circular references must be detected.

### Requirements

1. Parse `+ - * /`, parentheses, cell references and `SUM` over a range.
2. Evaluate lazily with caching; editing a cell invalidates the cells that depend on it.
3. Detect cycles and show `#CYCLE` for the cells involved.
4. Tests and `NOTES.md` on the dependency graph.

### Stretch goals

- Add `AVG`, `MIN`, `MAX`.
- Insert a row and rewrite references.
- Print a grid of results for a rectangular area.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Formulas and ranges evaluate correctly |
| Design | Parser, dependency graph and evaluator separate |
| Tests | Cycles, empty cells, divide by zero |
| Notes | Invalidation strategy explained |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Prepare for a written test mixing aptitude and C code-output questions; practise predicting output by hand.
2. Practise logic-heavy programming problems at increasing difficulty; reports say rounds get harder.
3. Know a hard cache problem such as LFU cache and a command-driven store with begin/commit/rollback; the 2024 account names both.
4. Prepare to build a small designed application in a sitting, with clean structure.
5. Write complete programs, not snippets, and test them.
6. Be ready for a full day of rounds.
7. Confirm the stages with your recruiter.

## What candidates report

We found no take-home reported for Zoho developers. The process described is a sequence of written and programming rounds, held over one or two days. This page documents it and offers a design-round style practice task.

| | |
|---|---|
| Roles | Software developer, web developer, front-end developer |
| Stack | C in the first test; C, C++ or Java later |
| Time box | Rounds over one or two days; written test 60 to 75 minutes, coding round 90 minutes to 3 hours, per one guide |
| Deliverable | Working programs, a small application built live from a spec and answers in interviews |
| How it is graded | Unknown |

A guide (undated) describes five stages: aptitude and C code output, a coding round, an advanced programming round in
which you build a small console application from a written spec while the interviewer adds requirements, a technical
interview that starts from that code, and HR. A Mar 2022 off-campus account describes a roughly two-hour face-to-face
advanced programming round (a family-tree problem). A Mar to Apr 2024 off-campus account describes two advanced
programming rounds, one building a command-driven store (set, get, unset, count, begin, commit, rollback) and one with an
LFU cache. A web developer report mentions a design-focused round.

Caveats: both pages we read say the advanced programming round is done live at the company, not at home, so we found no
take-home. The DesignGurus guide has no publication date. Confidence is unknown.

### Sources

- [DesignGurus: What is the Zoho interview process like](https://www.designgurus.io/answers/detail/what-is-the-zoho-interview-process-like-round-by-round), read 2026-12-13 (page loads; undated, footer copyright 2026): five stages; round 3 is a timed build of a small application in the interview session, not a task completed at home
- [GeeksforGeeks: Zoho interview experience, off-campus 2022](https://www.geeksforgeeks.org/zoho-interview-experience-off-campus-2022/), read 2026-12-13 (page loads; last updated 4 Mar 2022): five rounds, including a roughly two-hour face-to-face advanced programming round; no take-home
- [GeeksforGeeks: Zoho interview experience, software developer, off-campus 2024](https://www.geeksforgeeks.org/?p=1199887), read 2026-12-13 (page loads; events dated Mar and Apr 2024, last updated 30 Sep 2024): written test, HackerRank coding round, two advanced programming rounds that built an application, and an LFU cache question
- [Glassdoor: Zoho web developer interview questions (listing)](https://www.glassdoor.ca/Interview/Zoho-Web-Developer-Interview-Questions-EI_IE328604.0,4_KO5,18.htm), seen via search, read 2026-12-13 (undated, search snippet only): web developer programming and design rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/zoho-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

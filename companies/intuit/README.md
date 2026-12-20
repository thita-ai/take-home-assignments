---
company: Intuit
slug: intuit
reported_format: "Take-home reported only on one route (Uptime Crew); direct engineering hiring reports online assessments and Karat live interviews"
time_box: "4 to 5 hours on the one reported take-home; assessments 90 to 120 minutes"
last_reviewed: 2026-12-13
---

# Intuit take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/intuit](https://thita.ai/take-home-assignments/intuit?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/books.py` turns a list of bank transactions into a monthly report: money in, money out and spend by category. Categories come from keyword rules. The baseline is correct for clean data. Real bank feeds contain duplicates, refunds and vendors that the built-in rules have never seen.

### Requirements

1. Totals are in integer cents; out is reported as a positive number.
2. Document how you decided to treat exact duplicate transactions.
3. A refund reduces the category it belongs to rather than counting as income.
4. `NOTES.md`: what an accountant would object to in your approach.

### Stretch goals

- User-supplied rules take priority over built-in ones.
- Exact duplicates (same date, memo and amount) are counted once.
- Refund detection from the memo.
- A quarter view that rolls up three months.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Cents never drift; categories add up to the total |
| Domain sense | Duplicates, refunds and uncategorised spend are handled deliberately |
| Design | Rules are data, not nested ifs |
| Communication | Notes say where a human should review |

### Time box

Four hours to match the longest reported take-home; two is enough for the baseline plus stretch.

### How to submit to yourself

```
cd companies/intuit/starter
make test
STRETCH=1 make test     # fails until duplicates, user rules and refunds are handled; the quarter view has no shipped test
```

## How to stand out

1. Treat money as integers and say so in the first line of your README.
2. Make rules data you can extend, so the next category is a one-line change.
3. Show you thought about the user: an uncategorised bucket the user can fix beats a silent guess.
4. If a review conversation follows, be ready to extend your own code live; keep functions small.
5. Prepare for Karat-style live rounds on graphs and ordering separately.
6. In a craft demo, rehearse explaining your design out loud in five minutes.
7. Ask your recruiter which assessment platform and rules apply.

## What candidates report

Intuit's engineering loop is mostly reported as an online assessment followed by live interviews. A take-home appears in one place: reports from the Uptime Crew route describe a build challenge followed by a take-home of a few hours. Confidence is low; every candidate report below is a single account seen as an undated search snippet, and Intuit's own pages we read describe a craft demo, not a take-home.

| | |
|---|---|
| Roles | Software engineer (assessment and live interviews); Uptime Crew candidates for the take-home |
| Stack | Not stated |
| Time box | Take-home of 4 to 5 hours in one report; online assessments of about 90 to 120 minutes |
| Deliverable | Code uploaded to GitHub (one report); a larger open-ended project followed by a 30-minute review (another report) |
| How it is graded | Unknown |

The online assessment is described on HackerRank or Glider.ai with roughly three questions covering data structures, SQL and Bash. Karat live interviews are reported, with graph and topological-sort problems. Intuit's own hiring page (read in full) lists an engineer-specific interview set-up of 90 minutes in which engineers prepare "a technical question on their own to present during the onsite craft demo", then a 60-minute craft demonstration with four hiring team members, a 45-minute assessors interview, a 30-minute team member interview and a 30 to 60 minute manager interview. It mentions no take-home. Intuit's blog by a 2025 India hire describes a "craft demonstration" with data structures problems and low-level design, followed by design and AI-proficiency sessions, and also mentions no take-home (it refers to a "craft assignment" without saying where it is done).

### Sources

- [Intuit hiring process](https://www.intuit.com/careers/hiring-process/), read 2026-12-13, page undated (2026 footer): craft demo stages and timings; no take-home
- [How to ace your software engineer interview at Intuit](https://www.intuit.com/blog/social-responsibility/job-readiness/how-to-ace-your-software-engineer-interview-at-intuit/), read 2026-12-13, published 2025-07-22: one India hire's account of recruiter screen, craft demonstration and design sessions; no take-home named
- [Intuit interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Intuit-Interview-Questions-E2293.htm), seen via search snippets, undated, read 2026-12-13: Uptime Crew take-home of 4 to 5 hours and Karat reports; we could not confirm which review says what
- [Intuit interview experiences (1point3acres interview section)](https://www.1point3acres.com/interview), seen via search snippets, undated, read 2026-12-13: online assessment reports (HackerRank or Glider.ai, about three questions, 90 to 120 minutes); we could not confirm the exact threads

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/intuit-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

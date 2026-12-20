---
company: Thoughtworks
slug: thoughtworks
reported_format: "Take-home coding task (48 hours to 3 days) judged on clean code, object-oriented design and tests, followed by a pairing session that extends it"
time_box: "48 hours to 3 days to return it (two undated reports); the Jul 2026 report gives no limit"
last_reviewed: 2026-12-13
---

# Thoughtworks take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/thoughtworks](https://thita.ai/take-home-assignments/thoughtworks?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Model a bike-share system. Stations have a number of docks; riders take a bike from one station and return it to another. Track bikes, enforce capacity, and compute the fee for a trip from its duration with a free first half hour.

### Requirements

1. Cannot take a bike from an empty station or return to a full one.
2. A rider has at most one active trip.
3. Fees: free for 30 minutes, then a fixed amount per started 15 minutes, with a daily cap, all configurable.
4. Test-first, with commits showing the order; `NOTES.md` on design decisions.

### Stretch goals

- Rebalancing report: stations that are nearly empty or full.
- A new pricing plan (monthly pass) added without editing existing classes.
- A small command-line interface.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Design | Small classes with one job and clear names |
| Tests | Written first, readable, cover failure paths |
| Extensibility | A new pricing plan is a small change |
| Notes | Decisions and trade-offs explained |

### Time box

Four to six hours; reviewers report two to three days of calendar time.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Write the tests first and commit them first; test-driven development is part of what interviewers show.
2. Prefer small, well-named classes over clever code.
3. Expect to refactor your own submission in a pairing round; leave obvious seams.
4. Prepare to discuss flaws you would fix; one candidate did.
5. Do not over-engineer; the grading hints at clean code, not frameworks.
6. Include a README with how to run the tests.
7. Practise explaining design choices aloud to two people.

## What candidates report

Thoughtworks is one of the most consistently described cases. Reviewers across offices and years report a take-home, then a pairing or discussion round that builds on it.

| | |
|---|---|
| Roles | Developer (graduate to lead), software engineer |
| Stack | Candidate's choice in most reports |
| Time box | 48 hours in a Sydney report (undated); 3 days in a Singapore graduate report (undated); one candidate estimates 15+ hours across the whole process |
| Deliverable | A tested, clean solution, then an extension during pairing or a design discussion |
| How it is graded | A readable report (reported Jul 2026): clean code, object-oriented thinking and testing |

A Sydney candidate describes a 48-hour code challenge and then an hour-long two-on-one discussion of the solution. A
Singapore candidate had a 3-day deadline and three onsite rounds starting with pair programming to refactor the submitted
assignment. Another was asked to explain design choices and flaws they would change, and interviewers showed
test-driven development and helped refactor. Older reports mention a choice of three assignments testing algorithms and
object-oriented design. Other rounds include domain modelling, behavioural and logic tests.

Caveats: the one source we could read in full is a PracHub account (reported Jul 2026, published 4 Sep 2026); it names the
take-home's focus but gives no time limit. The time boxes come from undated Glassdoor snippets, and no official
Thoughtworks page describes the exercise and not high.

### Sources

- [PracHub: Thoughtworks software engineer interview experience](https://prachub.com/interview-experiences/thoughtworks-software-engineer-interview-experience-858fe780fc), read 2026-12-13 (page loads; reported Jul 2026, published 4 Sep 2026): "a take-home code challenge on clean code, object-oriented thinking, and testing", then a pairing-style round; no time limit stated
- [Glassdoor interview listing for Thoughtworks, Glassdoor](https://www.glassdoor.com/Interview/Thoughtworks-Interview-Questions-E38334.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): undated Sydney review of a 48-hour challenge and a two-on-one discussion, and an undated review of pairing on the submitted assignment; individual review IDs are not cited because we could not confirm which page holds which claim; a 3-day take-home and three onsite rounds, Singapore (undated)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/thoughtworks-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

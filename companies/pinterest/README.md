---
company: Pinterest
slug: pinterest
reported_format: "No project take-home found; reports describe online assessments that some candidates call take-homes"
time_box: "about 70 minutes in one report; a 2-week window to begin"
last_reviewed: 2026-12-13
---

# Pinterest take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/pinterest](https://thita.ai/take-home-assignments/pinterest?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Given a list of pins, each with an id, a creator, a topic and a score, build a feed builder that returns the top K pins subject to diversity rules: at most two pins per creator and no more than half the feed from one topic. Implement `build_feed(pins, k)` and explain your handling when the rules make K impossible.

### Requirements

1. Output is ordered by score, rules applied greedily, deterministic on ties.
2. Fewer than K pins are returned when the rules cannot be met; no rule is silently broken.
3. Tests for each rule alone and both together.
4. `NOTES.md`: why greedy is or is not optimal here, with a counter-example if there is one.

### Stretch goals

- Compare greedy with an exact approach on small inputs and measure how often they differ.
- Make the caps configurable.
- Efficiency analysis for a million pins.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Rules enforced; ties stable |
| Reasoning | An honest argument about optimality |
| Tests | Small hand-checkable cases |
| Communication | Limits and trade-offs spelled out |

### Time box

Two hours, our own figure for a task this size (the reported assessments are about 70 minutes in one account).

### How to submit to yourself

Run your tests and then write the counter-example paragraph; if you cannot find one, say what you tried.

## How to stand out

1. Read the time allocation and pace each section; reports say time is tight.
2. Solve the easy question completely before touching the hard one.
3. For a quiz section, answer fast and return to flagged items.
4. Test boundaries: K larger than the list, empty list, all pins from one creator.
5. If an ML assessment applies, review the algorithms you could be asked to implement from scratch.
6. Keep notes brief and factual.
7. Confirm the platform and window dates in your invitation.

## What candidates report

We found no public report of a project-style take-home at Pinterest. Reports describe online assessments, and some candidates call them take-homes because you complete them alone within a window. Confidence is low: each item is a single report seen as a search snippet, most are undated (one is from 2017), and they cover apprenticeship, internship and machine learning tracks rather than general software engineer hiring.

| | |
|---|---|
| Roles | Software engineer apprenticeship and internship, machine learning engineer (new grad and internship) |
| Stack | Not stated |
| Time box | One report: 2 weeks to start, then about 70 minutes in total; another candidate got 4 hours for one easy problem |
| Deliverable | Quiz answers and coding solutions; for the machine learning internship, implemented algorithms plus written answers |
| How it is graded | Unknown; candidates complain of too little time |

One report describes six quiz questions, a fill-in-the-blank and three coding problems in about 70 minutes. A 2017 report used the Lytmus platform. A new-grad machine learning engineer loop reportedly runs an assessment, a 20-minute HR call and four onsite rounds. We found no report of a multi-day project.

### Sources

- [Pinterest software engineer apprenticeship interview reviews (Glassdoor listing)](https://www.glassdoor.ca/Interview/Pinterest-Software-Engineer-Apprenticeship-Program-Interview-Questions-EI_IE503467.0,9_KO10,50.htm), read 2026-12-13 (search snippets only, reviews undated except a 2017 one that names Lytmus): assessment reports for the apprenticeship track

Also seen via search and not readable, so no link: a 1point3acres thread on a Pinterest machine learning internship online assessment (undated); it confirms an assessment exists for that track.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/pinterest-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

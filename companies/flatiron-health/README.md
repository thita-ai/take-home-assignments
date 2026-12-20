---
company: Flatiron Health
slug: flatiron-health
reported_format: "Take-home reported in several older Glassdoor snippets; roles and stack not stated"
time_box: "about 10 hours in one report; unknown otherwise"
last_reviewed: 2026-12-13
---

# Flatiron Health take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/flatiron-health](https://thita.ai/take-home-assignments/flatiron-health?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

You receive a CSV of synthetic treatment events: `patient_id,date,event,drug`. Events include `diagnosis`, `start`, `stop` and `visit`. Build a script that turns each patient's events into lines of therapy: a line starts at a `start`, absorbs further starts of drugs within 28 days of the first start in that line as part of the same regimen, and ends at the matching `stop`. A new line begins when a start falls outside that window.

### Requirements

1. Output one row per patient per line: patient, line number, drugs, start date, end date or open.
2. Records with impossible sequences (a stop before any start) are reported, not silently dropped.
3. `NOTES.md`: every clinical-style assumption you made, flagged so a domain expert can overrule it.

### Stretch goals

- Configurable window length.
- A quality report: counts by problem type.
- Tests built from tiny hand-made patients, one for each rule.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Each rule has a hand-checked example |
| Data care | Bad records surface in a report |
| Design | The window rule is isolated and configurable |
| Communication | Assumptions are explicit and marked for expert review |

### Time box

Four hours; one report claims ten, which is a reason to set your own cap.

### How to submit to yourself

Write tests with Python's `unittest`; then re-read your `NOTES.md` and ask whether a clinician could challenge each line without reading your code.

## How to stand out

1. Make assumptions explicit and reviewable; domain data is ambiguous by nature.
2. Never discard a record without counting it.
3. Test with tiny synthetic patients, one per rule.
4. Keep clinical-sounding constants in one config object.
5. Say what you would ask a clinician before trusting the output.
6. Cap your time even if the brief is vague, and note what you left out.
7. Prepare SQL and a machine-learning project story for later rounds, which the reports mention.

## What candidates report

Flatiron Health builds software and data products for cancer care and research. Several Glassdoor reviews, which we could only see as search snippets and which span 2016 to 2025, mention a take-home before or after early calls. Roles, stack and grading are not stated, and every claim is a single report. Confidence is low.

| | |
|---|---|
| Roles | Not stated in the snippets; software engineering and data-flavoured roles appear in later rounds |
| Stack | Unknown |
| Time box | One reviewer estimated about 10 hours; other reports give no figure |
| Deliverable | Code plus a write-up in one report; a short live coding session that resembled the take-home in another |
| How it is graded | Unknown; reviewers mention little feedback afterwards |

The reports mention a take-home before any HR conversation, a Codility take-home before phone interviews in an earlier process, a HackerRank test of three problems in 1 hour 40 minutes, and later rounds covering behavioural questions, SQL, machine learning projects and system design. Instructions were described as vague in one review.

### Sources

- [Flatiron Health interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Flatiron-Health-Interview-Questions-E844757.htm), seen via search snippets of several reviews, review dates ranging 2016 to 2025 as shown in the snippets, read 2026-12-13 (the listing itself returned HTTP 403 for us, and we could not confirm which review says what): a take-home before HR with short live coding, a take-home estimated at about 10 hours, a Codility test, a HackerRank test of three problems in 1 hour 40 minutes
- [Using machine learning to reimagine the infrastructure of cancer care (Flatiron)](https://resources.flatiron.com/flatiron-stories/using-machine-learning-to-reimagine-the-infrastructure-of-cancer-care), read 2026-12-13, published 2022-07-21: product context, "Everything starts with this high quality labeled data", abstractors label clinical data and models are trained on it

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/flatiron-health-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

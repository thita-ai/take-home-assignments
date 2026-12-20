---
company: MongoDB
slug: mongodb
reported_format: "Mostly online assessment and live rounds; one unverified lead-engineer snippet (undated) offers a choice of live interview or take-home"
time_box: "take-home estimated at 3 to 4 hours (one unverified, undated report)"
last_reviewed: 2026-12-13
---

# MongoDB take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/mongodb](https://thita.ai/take-home-assignments/mongodb?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a tiny in-memory document store. Documents are dictionaries with an `_id`. Support `insert`, `find(filter)` with equality, `$gt`, `$lt` and `$in` operators, simple projection of fields, and a secondary index on one field that speeds up equality lookups. Prove with a benchmark that the index helps, and that it stays correct after updates and deletes.

### Requirements

1. `find` results are identical with and without the index, tested on random data.
2. Update and delete keep the index consistent.
3. Nested field access with dotted paths such as `address.city`.
4. `NOTES.md`: when an index hurts, and how you would pick which fields to index.

### Stretch goals

- Compound filters with `$and` and `$or`.
- A query planner that picks the index when it helps and a scan otherwise.
- Unique indexes that reject duplicates.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Indexed and scanned results always match |
| Data structures | Index structure justified (hash versus sorted) |
| Benchmarking | A fair measurement with sizes stated |
| Communication | Notes explain trade-offs of indexing |

### Time box

Three to four hours, matching the reported estimate. Stop at four.

### How to submit to yourself

Run the random equivalence test, then the benchmark, and put both outputs in your notes.

## How to stand out

1. If offered a choice of live or take-home, ask how each is evaluated and decide on that basis; one reviewer regretted the take-home.
2. Cap your effort at the estimate and say what you left out.
3. Prove equivalence between the optimised and simple versions.
4. Know indexing trade-offs: write cost, memory, selectivity.
5. Prepare string dynamic programming (edit distance) and an API design sketch; the one readable report lists both.
6. Ask about feedback after a take-home before investing.
7. Prepare for an online assessment before the recruiter stage.

## What candidates report

Most MongoDB reports describe an online assessment, a recruiter screen, a phone interview and technical rounds. One lead software engineer report, seen only as a Glassdoor snippet, says the candidate was offered a choice between a live problem-solving interview and a take-home estimated at three to four hours. Confidence is low, and we could not attribute that snippet to a specific review.

| | |
|---|---|
| Roles | Software engineer; lead software engineer (the take-home choice report) |
| Stack | Not stated |
| Time box | Estimated 3 to 4 hours for the take-home option; the reviewer says they spent much longer |
| Deliverable | Not stated |
| How it is graded | Unknown; the reviewer got no feedback and advised choosing the live route |

An Aced (formerly Exponent) report for an L4 role in Ireland, undated, lists an online assessment, a recruiter call, a phone interview and technical rounds over about four weeks, with edit distance and "Design Twitter's API" as the listed topics. An earlier search snippet suggested a rate limiter; the page we read does not mention one, so we do not claim it. Nothing we found is an official MongoDB description.

### Sources

- [MongoDB software engineer interview, L4 Ireland (Aced, formerly Exponent)](https://www.aced.io/experiences/mongodb-software-engineer-interview-bcaba8), read 2026-12-13, undated (the page says the interview was about 5 months before our read and the process about 4 weeks): online assessment, recruiter screen, phone interview, technical interview of 3 questions across 3 rounds; coding topics listed are edit distance (phone) and "Design Twitter's API" (technical); no take-home and no rate limiter are mentioned (an earlier search snippet had suggested one; the page does not support it)
- [MongoDB interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/MongoDB-Interview-Questions-E433703.htm), read 2026-12-13 (search snippet only, undated): Glassdoor interview reviews for MongoDB, lead software engineer, mention a choice between a live interview and a take-home; we could not map the claim to a specific review, so no review ID is cited and the attribution is unverified

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/mongodb-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

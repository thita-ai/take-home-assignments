---
company: Amplitude
slug: amplitude
reported_format: "One 2024 Glassdoor report of a HackerRank take-home screen (snippet only); other reports describe live pair programming and live coding; a September 2026 third-party guide does not mention a take-home"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Amplitude take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/amplitude](https://thita.ai/take-home-assignments/amplitude?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A courier logs scans as `(parcel_id, stage, timestamp)` with stages such as `picked_up`, `sorted`, `out_for_delivery`, `delivered`. Implement `sla_report(scans, stages, sla_seconds)` that counts how many parcels completed the stages in order with each stage reached within `sla_seconds` of the previous one, and reports, for each adjacent pair of stages, how many parcels were late or never arrived. Then implement `redelivery_rate(scans, days)`: of parcels that had a `delivery_failed` scan, the share that reached `delivered` within `days` days.

### Requirements

1. A parcel counts for a stage only after completing the earlier stages, in order.
2. Duplicate scans do not restart progress; document how you pick which scan counts.
3. The input is not assumed sorted; state what you do about that.
4. `NOTES.md`: how you would compute this on a table with a billion scans.

### Stretch goals

- Strict mode where an unexpected stage between two expected ones flags the parcel.
- Report the median time between stages.
- Group results by depot.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Ordering and window rules are exact |
| Modelling | Event data structured for the queries |
| Tests | Hand-built users covering every outcome |
| Communication | Notes address scale and ambiguity |

### Time box

Three hours; no source gives a take-home time box, and pair-programming style runs shorter, so also time a one-hour version of `sla_report` alone.

### How to submit to yourself

Write one hand-built parcel for each outcome (never scanned, stuck after sorting, delivered on time, delivered late) and check each.

## How to stand out

1. Define "completes all stages" precisely before coding.
2. Sort by user and time first, or explain why you can skip it.
3. If pair programming, narrate and ask the interviewer to confirm ambiguous rules.
4. Know SQL for ordered-event queries using window functions.
5. Be ready for a LeetCode-style round as well.
6. Think in terms of events and entities (here parcels), not rows.
7. Confirm the format with your recruiter; reports vary and we could not confirm a take-home.

## What candidates report

For Amplitude, the product analytics company, we found one report of a take-home technical screen and several accounts of live rounds instead. A third-party guide describes three live-sounding stages and does not mention a take-home. Confidence is low.

| | |
|---|---|
| Roles | Software engineer; senior software engineer (pair programming report); software engineer II |
| Stack | Not stated |
| Time box | Unknown |
| Deliverable | A technical screen on HackerRank without an interviewer (2024 review); a pair-programmed events table (senior report) |
| How it is graded | Unknown |

A single 2024 Glassdoor review (search snippet, unconfirmed) describes a recruiter chat, then a take-home technical screen on HackerRank with no interviewer, after which the recruiter stopped responding. Other reports are live: a senior role was asked to build an events table by pair programming, and a February 2026 software engineer II report describes a third technical round in LeetCode style followed by a hiring manager round. The PracHub guide we read (published 22 September 2026) describes roughly three to five weeks, with a recruiter screen, technical deep dives and a final round, as candidates describe it. It does not say whether a take-home or online assessment exists.

### Sources

- [Amplitude software engineer interview guide (PracHub)](https://prachub.com/interview-guide/amplitude-software-engineer-interview-questions-guide-2026), read 2026-12-13, published 22 Sep 2026 (updated 24 Sep 2026): three stages (recruiter screen, technical deep dives, final round), about 3 to 5 weeks, described as "what candidates describe, not a published process"; it does not say whether a take-home or online assessment exists
- [Amplitude interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Amplitude-Interview-Questions-E1143936.htm), read 2026-12-13 (search snippets only): a 2024 review of a take-home HackerRank technical screen with no interviewer; a senior pair-programming events-table report (undated); a February 2026 software engineer II report; we could not confirm which review says which, so no review ID is cited
- [Amplitude software engineer experiences (Jointaro)](https://www.jointaro.com/interviews/companies/amplitude/experiences/role/software-engineer/), read 2026-12-13 (listing only, page returned 429 when fetched; contents not read), undated

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/amplitude-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

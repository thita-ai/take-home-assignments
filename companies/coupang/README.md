---
company: Coupang
slug: coupang
reported_format: "Coupang's careers page says that, depending on the role, candidates may be asked to complete an online coding assessment or take-home assignment, without describing it. Candidate reports describe a phone screen, then an onsite of coding and design rounds; no take-home task or time box was found"
time_box: "Not stated: the careers page gives no time limit; reported rounds are live"
last_reviewed: 2026-12-13
---

# Coupang take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/coupang](https://thita.ai/take-home-assignments/coupang?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A fulfilment centre has delivery drivers with a capacity (parcels) and a work window (start and end minute). Parcels have a weight in units, a pickup-ready minute and a promised-by minute. Assign parcels to drivers.

### Requirements

1. Assign each parcel to at most one driver, never exceeding capacity.
2. A parcel can only be assigned to a driver whose window covers a trip from ready time to the promised-by time, with a fixed trip duration in minutes.
3. Maximise the number of parcels delivered on time; ties go to the lower total weight left over.
4. Return the assignment and the list of unassignable parcels with a reason each.
5. Tests: no drivers, one driver with zero capacity, all parcels late, and ties.

### Stretch goals

- A greedy and an exact approach, with a test that shows where greedy fails.
- Handle several trips per driver.
- Explain complexity and when the exact approach becomes too slow.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Constraints respected; ties deterministic |
| Algorithm | Reasoned choice and honest complexity |
| Tests | Edge cases and a counter-example to greedy |
| Communication | Notes on trade-offs |

### Time box

Two hours for the core, three with stretch goals.

### How to submit to yourself

Run the tests, then try to break your own solution with a random generator against the exact approach.

## How to stand out

1. Prepare for live coding, which is what reports describe; practise in a plain shared editor.
   (A take-home or online assessment is possible depending on the role, per the careers page, so ask the recruiter.)
2. Prepare algorithms and CS fundamentals for the phone screen, including dynamic programming, which one report mentions.
3. For design rounds, practise both low-level (classes, an API) and high-level design, and rehearse ticketing or booking-style prompts.
4. Say it aloud when pseudocode is acceptable: one L6 report says it was, so ask early.
5. Practise timed problems in an online editor, since the careers page and a third-party guide both mention an online coding assessment.
6. Prepare behavioural stories with the Amazon-style structure that one reviewer compared the process to.
7. Ask your recruiter whether your level and location use the same loop.

## What candidates report

Coupang is the South Korean e-commerce and logistics company known for rocket delivery. Coupang's careers page says candidates "may be asked to complete an online coding assessment or take-home assignment" depending on the role, but we found no candidate report describing a take-home task, and the page gives no format or time limit. Candidate reports describe live coding and design rounds.

| | |
|---|---|
| Roles | Software engineers at L5 (senior) and L6 (staff) levels, new graduates (SDE) |
| Stack | Language of your choice in the reports; not stated otherwise |
| Time box | Not applicable; live rounds |
| Deliverable | Working code in a shared editor; for one L6 report, an API-style feature where pseudocode was accepted |
| How it is graded | Algorithmic skill and problem-solving, then design and behavioural rounds |

**What recurs.** A phone screen on algorithms and CS fundamentals, and an onsite built from coding rounds, a design round (low-level and high-level) and a behavioural round. One 2021 Seoul-based review compared the loop to Amazon's.

**What is a single report.** The L5 Bangalore account of two coding rounds, one design round and one behavioural round; an L6 account in which the coding round was an API feature and pseudocode was fine; dynamic programming and movie-ticketing design prompts.

**What we could not find.** Any description of a take-home task, its length or its grading. One search summary attributed "Zoom, Microsoft Teams and HackerRank" to the careers page, but the text we fetched on 2026-12-13 did not show that line, so we do not rely on it. The careers FAQ says online interviews are normally on camera and that the recruiting team sends separate tool instructions.

### Sources

- [Coupang careers: interview tips](https://www.coupang.jobs/en/interview-tips/), undated (page footer shows 2026), read 2026-12-13 (loaded): four stages; says that depending on the role candidates may be asked to complete an online coding assessment or take-home assignment; no format or time limit given
- [Coupang careers: FAQ](https://www.coupang.jobs/en/faq/), undated, read 2026-12-13 (loaded): online interviews normally on camera, tool instructions sent by the recruiting team, online and in-person evaluated equally
- [LeetCode Discuss: Coupang L5 Senior Software Engineer interview experience](https://leetcode.com/discuss/post/6599501/coupang-interview-experience-l5-senior-s-bbmh/), post date not read (page returned 403), seen via search snippet 2026-12-13: two coding rounds, a design round, a behavioural round
- [LeetCode Discuss: Coupang L6 Staff Software Engineer, phone screen and full loop](https://leetcode.com/discuss/interview-experience/5540593/Coupang-L6-Staff-Software-Engineer-or-Phone-Screen-%2B-Full-Loop/), undated (403), read 2026-12-13 (search snippet only): coding design as an API feature
- [1point3acres: Coupang full-time SDE onsite, 2025](https://www.1point3acres.com/interview/thread/1110918), 2025 per the listing, read 2026-12-13 (403; search snippet only): onsite structure for new graduates
- [PracHub: Coupang software engineer interview guide 2026](https://prachub.com/interview-guide/coupang-software-engineer-interview-questions-guide-2026), published 22 September 2026, updated 24 September 2026, read 2026-12-13 (loaded): third-party, candidate-reported stages: HR screen, one online coding assessment, onsite loop with coding, system design and behavioural rounds; no take-home mentioned
- Glassdoor interview reviews for Coupang, software engineer, seen via search, December 2026 (review pages not loaded): none seen describing a take-home: [Coupang interview listing](https://www.glassdoor.com/Interview/Coupang-Interview-Questions-E914956.htm), read 2026-12-13

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/coupang-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

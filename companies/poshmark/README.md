---
company: Poshmark
slug: poshmark
reported_format: "Take-homes reported rarely: a 2018 junior web task with a 48-hour window and a multi-day security case reported Dec 2025; software engineers mostly report live interviews"
time_box: "48 hours (2018 report); three days (security case reported Dec 2025)"
last_reviewed: 2026-12-13
---

# Poshmark take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/poshmark](https://thita.ai/take-home-assignments/poshmark?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a listing search and sort module for a resale marketplace. Listings have a title, brand, size, price, condition and created-at. Support keyword search, filters (brand, size, price range) and sorting by newest, price low-to-high or relevance.

### Requirements

1. Keyword search over title and brand with simple ranking (title matches before brand matches).
2. Filters combine with AND; each can be omitted.
3. Pagination with a cursor that stays stable if new listings appear.
4. Tests and `NOTES.md` on an inverted index versus scanning.

### Stretch goals

- Typo tolerance for one-character mistakes.
- 'Price drop' alerts: notify when a saved search gains a cheaper match.
- Boost listings from sellers with high ratings, with the boost documented.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Filters and sorts behave on edge inputs |
| Design | Index, filters and ranking separate |
| Tests | Empty results, ties, pagination across inserts |
| Notes | Trade-offs honest |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Say when you will start if a window applies; one report required it.
2. Ask about feedback timing when you submit; one candidate heard nothing.
3. Cursor-based pagination is a differentiator.
4. For live rounds, practise graph problems such as topological sort and basic array questions.
5. State complexity for search with and without an index.
6. For security roles, structure a case study as threat model, findings, fixes and priorities.
7. Keep your README short and runnable.

## What candidates report

Poshmark reports are sparse. We found a dated junior take-home, a multi-day security case, and recent live interviews with array and graph questions for software engineers.

| | |
|---|---|
| Roles | Junior web applications engineer (2018), security engineer (reported Dec 2025), senior software engineer (Sep 2025, live) |
| Stack | Unknown |
| Time box | 48 hours from start (2018); a three-day case (security, reported Dec 2025) |
| Deliverable | A coding assignment or a case study presented to the team |
| How it is graded | Unknown; the 2018 candidate heard nothing back |

The 2018 candidate received the assignment the day they applied, had to say when they would start, submitted it and never
heard back (search snippet only). The PracHub security report, which we read in full, says the candidate was "given a
three-day window to put together a presentation" covering network and endpoint standardization, compliance, IAM design, a
rollout plan and risk planning, with sample automation code and scripts. A September 2025 senior software engineer was
asked an array question and a graph problem based on Kahn's algorithm in live interviews.

Caveats: only one of these is a software engineering take-home and it is from 2018; the readable 2025 take-home is a
security case; there is no official Poshmark page. Confidence stays low.

### Sources

- [Glassdoor interview reviews for Poshmark (listing)](https://www.glassdoor.com/Interview/Poshmark-Interview-Questions-E646480.htm), seen via search, read 2026-12-13, reviews dated 2018 (junior web applications engineer, 48-hour take-home), Sep 2025 (senior software engineer, live array and graph questions) and one further undated recent report; individual review pages not confirmed, so no review IDs are cited
- [PracHub: Poshmark security engineer, three-day take-home security case](https://prachub.com/interview-experiences/poshmark-security-engineer-interview-with-a-three-day-take-home-security-case-38339), read 2026-12-13 (page loads; it says the interview was reported Dec 2025 and shows a publication date of 3 Dec 2026): three-day presentation case on network and endpoint standardization, compliance, IAM, rollout and risk, with sample automation code

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/poshmark-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

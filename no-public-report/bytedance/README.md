---
company: ByteDance
slug: bytedance
reported_format: "No public SWE take-home report found; engineering candidates describe HackerRank-style online assessments and onsite coding"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# ByteDance take-home assignment

## Practice assignment

*No public take-home has been reported for ByteDance; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/bytedance](https://thita.ai/take-home-assignments/bytedance?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a feed ranking and de-duplication module. Videos have an engagement score and a creator; a user's feed must be sorted by score, never show a video the user has already seen, and not show more than two videos from the same creator in a row.

### Requirements

1. Ranking by score with a documented tie-break.
2. Seen-set filtering that is efficient as the history grows.
3. Creator spacing rule enforced on the final list, even if it lowers the score order slightly.
4. Tests and `NOTES.md` on complexity.

### Stretch goals

- Add a freshness boost and show how it changes the order.
- Stream the feed in pages that stay stable between requests.
- Add an exploration slot: one in ten items from lower-ranked videos, chosen deterministically.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Rules hold on random and adversarial inputs |
| Design | Ranking and constraint passes separated |
| Efficiency | Stated complexity, matches code |
| Tests | Edge cases: one creator only, empty history |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Prepare for timed online assessments: four problems in two hours is the reported shape.
2. State the complexity of each approach before coding it.
3. Practise greedy plus heap problems; creator spacing is a rearrangement problem.
4. Test with one creator only; it is the classic failure.
5. For onsite project questions, prepare a clear story of a system you built, with trade-offs.
6. Do not assume a take-home; ask your recruiter which format applies.
7. Keep your submission readable under time pressure.

## What candidates report

We found no first-hand report of a take-home for ByteDance or TikTok software engineers as of December 2026. The reports we found describe online assessments. One take-home appears in a product manager report, which does not apply to engineers.

| | |
|---|---|
| Roles | Software engineer, backend intern, new graduate (assessments); product manager (the one take-home) |
| Stack | Unknown |
| Time box | One undated Glassdoor review reports four medium-to-hard problems in 120 minutes |
| Deliverable | Solved coding problems |
| How it is graded | Unknown |

Several 1point3acres threads cover assessments (one is dated August 2023; the others are undated). A full-time onsite thread mentions a project question alongside a LeetCode-style exercise.

### Sources

- [1point3acres: ByteDance TikTok online assessment experience, thread 1034770](https://www.1point3acres.com/interview/thread/1034770), read 2026-12-13 (undated; the page returned HTTP 403, so title and search snippet only): online assessment questions
- [1point3acres: ByteDance (TikTok) SDE online assessment, Aug 2023, thread 1082870](https://www.1point3acres.com/interview/thread/1082870), read 2026-12-13 (dated August 2023 in its title; HTTP 403, snippet only): assessment format
- [1point3acres: ByteDance full-time onsite, thread 1111685](https://www.1point3acres.com/interview/thread/1111685), read 2026-12-13 (undated; HTTP 403, snippet only): a project question alongside a LeetCode-style exercise
- [Glassdoor interview reviews for TikTok, software engineer, seen via search, December 2026](https://www.glassdoor.com/Interview/TikTok-Interview-Questions-E2230881.htm), read 2026-12-13 (listing page; the review date was not visible): a HackerRank test of several problems in two hours
- [PracHub: ByteDance product manager interview, April 2025](https://prachub.com/interview-experiences/bytedance-product-manager-interview-experience-tiktok-ecosystem-questions-rejected-two-days-later), read 2026-12-13 (dated April 2025 per the post; HTTP 403, snippet only): the only take-home found, for a non-engineering role

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/bytedance-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

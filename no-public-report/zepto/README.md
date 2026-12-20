---
company: Zepto
slug: zepto
reported_format: "No take-home found; reports describe DSA, low-level design, machine coding for frontend roles and hiring-manager rounds"
time_box: "about 90 minutes for a frontend machine coding round (a 2023 report); others unspecified"
last_reviewed: 2026-12-13
---

# Zepto take-home assignment

## Practice assignment

*No public take-home has been reported for Zepto; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/zepto](https://thita.ai/take-home-assignments/zepto?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a feature of the kind a quick-commerce backend needs: an inventory feed with per-store stock, where updates arrive from stores and customers read stock levels. Updates may arrive out of order and duplicated. Implement `apply_update(store, sku, quantity, version)` and `get_stock(store, sku)`, and make reads cheap. Any language, in about two and a half hours.

### Requirements

1. An update with a lower or equal `version` than the stored one for that store and sku is ignored; a higher one replaces it.
2. `get_stock` returns the quantity and version; unknown items return 0 with version 0.
3. A `low_stock(store, threshold)` listing sorted by quantity then sku, without scanning every item for every call (maintain an index).
4. Thread safety for concurrent updates to different skus without a global lock, and a stress test with eight threads.
5. README: invariants, complexity and what you would change to persist this in a database.

### Stretch goals

- Add a bounded history per item with an injected clock and expire entries after a time.
- Add batch updates that are applied atomically per store.
- Benchmark `low_stock` with 100000 items.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Versions respected, duplicates ignored, index consistent |
| Design | Index maintained incrementally; locks per store or sku |
| Tests | Out-of-order, duplicates, thresholds, concurrent stress |
| Communication | Invariants and persistence story |

### Time box

Two and a half hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- version 5 then version 3 leaves version 5 in place;
- the same update twice changes nothing the second time;
- `low_stock` reflects a decrease immediately and does not list items at or above the threshold;
- eight threads applying 10000 random updates end with the index matching a recomputation from scratch.

## How to stand out

1. Ask which round format you have. Reports show DSA, LLD and, for frontend, machine coding; backend feature rounds appear in some.
2. For frontend, practise a custom table or list in vanilla JavaScript and React within 90 minutes, with a performance discussion.
3. For backend, be ready to write schema and APIs for a small domain, which a 2025 report lists.
4. Think about version, idempotency and ordering: they matter in inventory and order systems (our inference).
5. Practise explaining while coding, since rounds are live.
6. Prepare a hiring-manager conversation: ownership, speed and ambiguity.
7. Do not rely on old reports; formats changed between 2022 and 2025.

## What candidates report

We found no public report of a take-home at Zepto. Candidates describe DSA, LLD, schema and API design rounds, plus machine coding for frontend roles and a recent backend feature round. Practice assignment is generic.

| | |
|---|---|
| Roles | SDE-1, SDE-2, frontend, backend reports |
| Stack | React and vanilla JavaScript for frontend machine coding |
| Time box | 90 minutes for a frontend custom table task (2023 report) |
| Deliverable | Live code in an editor, with follow-up questions on performance |
| How it is graded | Unknown |

**What is reported.** A 2023 report describes a 90-minute round building a custom table in vanilla JavaScript with a performance follow-up. A Glassdoor review for an SDE-II frontend lists a JavaScript round, a React machine coding round and a hiring manager round. A December 2024 backend review mentions a machine coding round to develop a feature and a negative experience. A 2025 post describes two rounds, DSA with problem solving and LLD plus database schema and APIs, without a machine coding round. A 2023 SDE-2 account lists DSA, LLD, hiring manager and HR rounds.

**Not found.** A take-home.

### Sources

- [Zepto interview experience, Sept 2023 (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/zepto/zepto-interview-experience-by-shivam-garg-sep-2023-exp-0-2-years), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): vanilla JS custom table, 90 minutes
- [Glassdoor interview reviews for Zepto](https://www.glassdoor.co.in/Interview/Zepto-India-Interview-E5917945.htm), seen via search snippets 2026-12-13, individual reviews undated: frontend rounds including React machine coding
- [LeetCode Discuss posts for Zepto](https://leetcode.com/discuss/interview-experience?query=Zepto), seen via search snippets 2026-12-13, specific post not re-confirmed (dated 2024; listing page linked, not the post): backend loop description (post: Zepto SDE-1 Bangalore Sept 2024 (LeetCode discuss))
- [Zepto SDE-2 FTE interview experience (GeeksforGeeks)](https://www.geeksforgeeks.org/?p=973334), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): DSA, LLD, hiring manager and HR rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/zepto-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

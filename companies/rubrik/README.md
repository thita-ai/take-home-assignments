---
company: Rubrik
slug: rubrik
reported_format: "No take-home found; reports describe a timed online assessment (60 to 90 minutes) followed by live coding or debugging rounds"
time_box: "60 to 90 minutes for the online assessment (reports)"
last_reviewed: 2026-12-13
---

# Rubrik take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/rubrik](https://thita.ai/take-home-assignments/rubrik?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Practise a 75-minute set. Problem one: implement a thread-safe bounded blocking queue with `put`, `get` and `close` where `get` on a closed empty queue raises. Problem two: given a stream of `(timestamp, key)` events, return keys that appeared at least `k` times within any window of `w` seconds. Use Python, Java or C++.

### Requirements

1. The queue must never lose or duplicate items under several producers and consumers; show a stress test with at least four threads.
2. `close()` wakes blocked consumers and rejects further puts.
3. Problem two runs in O(n) or O(n log n) with bounded memory per key, with a stated window rule.
4. Write complexity and a short concurrency argument (why no deadlock) in comments or notes.
5. After the timed block, write the first race condition you could imagine and how a test would reveal it.

### Stretch goals

- Add a timeout to `get` and test it with an injected clock.
- Add a fairness guarantee for waiting producers and explain its cost.
- Port the queue to a lock-free design and explain why it is hard.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No lost or duplicate items; close semantics |
| Concurrency | No deadlock, no busy waiting, justified locking |
| Efficiency | Window problem in the stated bound |
| Communication | Plain argument for safety |

### Time box

Seventy-five minutes, then fifteen for notes.

### How to submit to yourself

There is no starter, since the reported assessment is platform-based. Set a timer. Self-check list:

- a stress test with four producers and four consumers moves 100000 items with no loss or duplicates;
- a consumer blocked on an empty queue wakes up on close;
- a put after close is rejected;
- the window problem handles events at exactly the window boundary as your rule says.

## How to stand out

1. Review multithreading and concurrency; one candidate says Rubrik focuses on it. Know locks, condition variables and deadlock.
2. Practise dynamic programming on strings, which one 2025 report names, and the graph, hashing, greedy, interval and heap topics a guide lists.
3. Allocate time by difficulty. Reports include one hard problem among four.
4. Practise debugging in live rounds; reports mention debugging as a stage.
5. Write a stress test for any concurrent code you produce; it is what convinces a reviewer.
6. For experienced roles prepare operating systems and distributed systems fundamentals.
7. Do not expect a take-home; spend the time on timed practice instead.

## What candidates report

We found no take-home for Rubrik. Candidates describe a timed online coding assessment, often at LeetCode medium to hard, then live coding or debugging and rounds that probe concurrency. The practice assignment is generic.

| | |
|---|---|
| Roles | Software engineer, new grad, intern and distributed systems reports |
| Stack | Any language on the platform; multithreading concepts are emphasised |
| Time box | 75 minutes (a Pune 2024 report), 60 minutes with one problem (a 2025 new grad), 90 minutes with three questions (an intern report) |
| Deliverable | Auto-graded code, then live rounds |
| How it is graded | Test cases on the platform; later rounds are live |

**What is reported.** A 75-minute assessment for a 2024 Pune role; a 60-minute single dynamic programming on strings problem for a 2025 new grad; a 90-minute three-question assessment for an internship; a 2026 Glassdoor review with a HackerRank-style assessment of four problems, one hard. One candidate says Rubrik focuses a lot on multithreading and concurrency. The assessment leads to a live coding or debugging round and one candidate says it was sent automatically after applying.

**Not found.** A take-home assignment.

### Sources

- [Glassdoor interview reviews for Rubrik](https://www.glassdoor.com/Interview/Rubrik-Interview-E955861.htm), seen via search snippets 2026-12-13, individual reviews undated: online assessment details
- [LeetCode Discuss posts for Rubrik](https://leetcode.com/discuss/interview-experience?query=Rubrik), seen via search snippets 2026-12-13; the search page is linked, not the individual posts, and none was re-opened. Posts reported: (1) Rubrik software engineer (CPD) Pune 2024 (2024): 75-minute assessment and rounds; (2) Rubrik new grad 2025 (2025): one-problem assessment
- [1point3acres interview board](https://www.1point3acres.com/interview/), seen via search snippets 2026-12-13, specific post not re-confirmed (dated 2024; listing page linked, not the post): three-question format (post: Rubrik SDE internship 2024 online assessment (1point3acres))

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/rubrik-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

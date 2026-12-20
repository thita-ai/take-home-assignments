---
company: Sprinklr
slug: sprinklr
reported_format: "No take-home found; reports describe an online test of about three coding questions, then 2 to 3 live technical rounds (DSA, low-level design, Java, caching design)"
time_box: "unknown; no time box reported for the online test"
last_reviewed: 2026-12-13
---

# Sprinklr take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/sprinklr](https://thita.ai/take-home-assignments/sprinklr?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a support-ticket escalation queue. Tickets arrive with an id, a priority (1 is most urgent) and a service-level deadline in seconds. `add(ticket, now)` enqueues a ticket; `next_ticket(now)` returns the ticket an agent should handle next: the most urgent priority among tickets whose deadline has not passed, ties broken by earliest deadline; `escalate_overdue(now)` returns every ticket whose deadline has passed, each with its priority raised by one level (never above 1), and returns it to the queue with a fresh deadline. Tickets can be resolved (`resolve(id)`) at any time. Do not use a sorted-list rescan on every call, and write the heap yourself, with no heap library.

### Requirements

1. Time is injected through `now`; nothing calls the system clock.
2. `add`, `next_ticket` and `resolve` run in logarithmic time or better, using lazy deletion for resolved tickets.
3. Priority and deadline ties are broken deterministically and documented.
4. A test that resolves a ticket sitting in the middle of the heap and checks it is never returned.
5. `NOTES.md`: the complexity of every operation, and the class and interface design you would use if tickets arrived from several channels.

### Stretch goals

- A per-customer cap on open tickets, enforced in constant time.
- Persistence: snapshot the queue to JSON and restore it without changing the order.
- A low-level design write-up of how channel adapters, the queue and the agent assignment would be separate classes.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Ordering, escalation and resolution behave as documented |
| Understanding | You can explain why each operation has its complexity |
| Design | A clean interface that hides the heap and the lazy deletion |
| Communication | Trade-offs and tie-breaking rules explained |

### Time box

Two hours. No time box is reported for any Sprinklr online test, so this is our choice.

### How to submit to yourself

Compare your queue against a brute-force version that re-sorts a list on every call, using random operations and a fixed seed, then explain lazy deletion aloud.

## How to stand out

1. Prepare to build core structures by hand (a heap, a map) and explain their complexity; reports mention DSA and caching design questions.
2. Practise low-level design problems with clean class boundaries.
3. Know Java collections internals if you interview in Java.
4. Pace three online coding questions.
5. Explain your reasoning aloud in the live rounds.
6. Ask what the role's stack is, since Java depth was reported.
7. Verify the process with your recruiter.

## What candidates report

We found no public evidence of a take-home at Sprinklr. Reports describe an online test, usually three coding questions on HackerEarth or HackerRank, followed by two to three live technical rounds on data structures, low-level design and Java, and a possible HR round. Reports are mostly from India (campus and experienced hiring) and span 2020 to 2026. All are anecdotal and we saw them as search snippets or one short write-up. Confidence is low that no take-home exists.

| | |
|---|---|
| Roles | Product engineer, SDE-1, senior lead, interns |
| Stack | Java emphasis in candidate reports |
| Time box | Not stated for the online test; technical rounds are live |
| Deliverable | About three coding questions online; DSA, low-level design and caching design problems live |
| How it is graded | Unknown |

A 2026 SDE-1 report (found via search, May 2026) describes a medium-to-hard DSA assessment and a technical round on caching (LRU, then LFU). A June 2026 post describes an online assessment of three medium-to-hard problems (graphs, 2D dynamic programming, bit manipulation). A November 2025 senior lead report describes two DSA questions in the first round. A 2023 product engineer account describes an online assessment then technical rounds, and older campus reports (2020 to 2024) describe three-question tests on HackerEarth. One earlier note about implementing a hash map with follow-ups came from a search snippet we could not re-confirm, so we do not rely on it.

### Sources

- [Sprinklr interview experience (LeetCode discuss)](https://leetcode.com/discuss/post/8345557/sprinklr-interview-experience-by-vishoov-5sg5/), posted around 2026-06 per search listing, read 2026-12-13 (search snippet only; page blocked): three medium-to-hard online problems, then technical rounds
- [My Sprinklr SDE-1 interview experience (LeetCode discuss)](https://leetcode.com/discuss/post/8140072/my-sprinklr-sde-1-interview-experience-b-tn4w/), posted around 2026-05 per search listing, read 2026-12-13 (search snippet only; page blocked): DSA-based assessment, caching design round
- [Sprinklr senior lead interview, 5.5 years of experience (LeetCode discuss)](https://leetcode.com/discuss/interview-experience/7399587), November 2025 per search listing, read 2026-12-13 (search snippet only): two DSA questions in the first round
- [Sprinklr interview experience for product engineer 2023 (GeeksforGeeks)](https://www.geeksforgeeks.org/sprinklr-interview-experience-for-product-engineer-2023/), 2023, read 2026-12-13 (search snippet only): online assessment then technical rounds
- [Glassdoor interview reviews for Sprinklr, seen via search, December 2026](https://www.glassdoor.com/Interview/Sprinklr-Interview-Questions-E427532.htm), read 2026-12-13 (search snippets only, review dates not confirmed): one coding round and three technical rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/sprinklr-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

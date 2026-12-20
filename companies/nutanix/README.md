---
company: Nutanix
slug: nutanix
reported_format: "Online assessment (HackerRank, 90 minutes to 4 hours, 24 to 72 hour windows), occasionally home tasks, then technical interviews"
time_box: "90 minutes to 4 hours; 24 to 72 hour link windows"
last_reviewed: 2026-12-13
---

# Nutanix take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/nutanix](https://thita.ai/take-home-assignments/nutanix?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Practise a three-hour set. (1) Merge `k` sorted lists of integers into one sorted list in O(n log k). (2) Reorder a singly linked list `L0, L1, ..., Ln` in place into `L0, Ln, L1, Ln-1, ...`. (3) Given a binary tree and two node values, return their lowest common ancestor, or none if either is missing. (4) A plain-JavaScript or React type-ahead search box over a fixed list of 1,000 names, with a debounced filter, keyboard navigation of the results with arrow keys and Enter, and a clear button. Any language for 1 to 3.

### Requirements

1. Solve parts 1 to 3 within 90 minutes with your own tests and written complexity.
2. Part 1 uses a heap of size k, not a full sort, and explains how it handles empty lists.
3. Part 2 changes links, not values; test lists of length 0, 1, 2, 3, 4 and 5.
4. Part 3 handles a missing value, one node being the ancestor of the other, and a single-node tree.
5. Part 4 in 60 minutes: keyboard accessible, state kept separate from rendering, an injectable timer for the debounce, a test or manual script for each action.

### Stretch goals

- Make part 1 lazy, so it yields results without building the whole merged list.
- Do part 3 iteratively.
- Highlight the matching part of each name in part 4.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | All parts pass your tests, including empty and single-element cases |
| Efficiency | Heap for the k-way merge, linear passes for list and tree |
| Tests | Edge cases listed above |
| UI quality | Accessible, simple, state separate from view |

### Time box

Three hours: 90 minutes for parts 1 to 3, 60 for part 4, 30 for notes. This matches the reported 90-minute to four-hour range only loosely; choose your own box if your invitation states one.

### How to submit to yourself

There is no starter, since reports describe platform-based tests. Set a timer. Self-check list:

- merging with an empty list among the inputs works;
- reordering a 5-node list gives 1,5,2,4,3;
- a node that is its own ancestor in the pair returns that node;
- the UI works with the keyboard only.

## How to stand out

1. Check the time limit and window. Reports range from 90 minutes to four hours, with link windows of 24 to 72 hours.
2. Know that the timer may start when you open the link, and plan a quiet block.
3. Practise the reported topics: heaps and top-k, linked lists, trees.
4. Share your screen without panic: one report requires it during the test, so practise coding while sharing.
5. For full stack roles, prepare a small React UI quickly and cleanly.
6. If tasks are emailed to complete at home, treat them like a take-home: README, tests, notes.
7. Prepare for the one-hour technical interviews that follow with a conversation about your solution.

## What candidates report

Candidates describe a Nutanix online assessment of two or three algorithmic problems, sometimes with long link windows and a 4-hour limit, and in a few cases tasks sent by email to complete at home. No official page describes it.

| | |
|---|---|
| Roles | MTS-1 DevEx, intern, new grad, systems reliability and full stack reports |
| Stack | Any language on HackerRank; a React to-do list UI is reported for a full stack role |
| Time box | 90 minutes for 2 or 3 problems; a 4-hour test of 3 tasks; a 4-hour single assignment; windows of 24 to 72 hours to start |
| Deliverable | Auto-graded code or tasks emailed to complete at home |
| How it is graded | Not published; reports say easy to medium LeetCode level |

**What recurs.** An online assessment on HackerRank first. Candidates describe 90 minutes with two coding challenges and screen sharing, 90 minutes with three DSA questions on a link that stays open for 24 hours, a 72-hour window for a LeetCode-medium assessment and a four-hour test of three algorithmic tasks.

**What is one report.** An intern in Belgrade received several tasks by email to do at home before a technical interview. A 2024 candidate had one four-hour assignment, then two one-hour technical interviews. A full stack candidate was asked for a React to-do list UI. Topics: trees, linked lists, top-k elements, swap nodes in pairs.

### Sources

- [Glassdoor interview reviews for Nutanix](https://www.glassdoor.co.uk/Interview/Nutanix-Interview-E429159.htm), seen via search snippets 2026-12-13, individual reviews undated: assessment formats
- [LeetCode Discuss posts for Nutanix](https://leetcode.com/discuss/interview-experience?query=Nutanix), seen via search snippets 2026-12-13, specific post not re-confirmed (dated 2025; listing page linked, not the post): HackerRank OA account (post: Nutanix MTS-1 DevEx OA 2025 (LeetCode discuss))
- [Nutanix interview experience, April 2023 (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/nutanix/nutanix-interview-experience-apr-2023-exp-0-2-years), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): rounds and topics

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/nutanix-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

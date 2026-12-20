---
company: Reddit
slug: reddit
reported_format: "No take-home found in public reports; live coding, system design and behavioral rounds are what candidates describe"
time_box: "Unknown"
last_reviewed: 2026-12-13
---

# Reddit take-home assignment

## Practice assignment

*No public take-home has been reported for Reddit; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/reddit](https://thita.ai/take-home-assignments/reddit?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory comment thread. Comments have an id, a parent id (or none for top level), an author, a body, a score and a creation time. Provide a function that returns the visible tree for a post given a sort mode, a depth limit and a per-level child limit, with a "more replies" marker where children were cut.

### Requirements

1. Insert comments in any order; a reply that arrives before its parent is held and attached when the parent appears.
2. Sort modes: `new` (newest first), `top` (score descending, ties by time) and `best`, which ranks by the lower bound of a Wilson confidence interval on upvotes versus downvotes.
3. Depth limit and per-level limit, with a marker that carries the number of hidden descendants.
4. A deleted comment keeps its place in the tree, with the body replaced by a marker, if it has replies; otherwise it disappears.
5. Tests including a deep chain (a few thousand levels) that must not hit the recursion limit.

### Stretch goals

- Pagination: given a "more replies" marker, fetch the next page of children.
- Collapse a branch whose score falls below a threshold.
- Vote updates that re-rank only the affected sibling list.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Orphans attach later; counts of hidden descendants are right |
| Algorithms | Iterative traversal; sorting each sibling list once |
| Design | Sort modes are separate, swappable key functions |
| Tests | Deep chain, out-of-order insert, tie-breaks, a deleted parent with children |
| Communication | Notes justify the Wilson bound and say what you would index at scale |

### Time box

Three hours.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Because no take-home is reported, ask the recruiter what each round is and which tools you may use; do not prepare for one format only.
2. Be able to talk through a forum-shaped design: feeds, ranking, votes, comment trees, moderation. Reviews mention design questions on a Reddit clone and on recommendations.
3. Know why a plain score or a simple ratio ranks badly, and what a confidence bound fixes.
4. Write iterative traversal for trees that can be very deep.
5. Prepare one project story with a hard trade-off, since a behavioral question about a challenging project is reported.
6. Use the product as a user for an evening and note three things you would build or fix; it makes design answers concrete.

## What candidates report

This page is about Reddit the employer (Reddit, Inc.), not about posts on the Reddit site. We found no public report of a take-home for Reddit engineering roles. What follows says that plainly, lists what candidates do describe, and offers an original practice task on threaded comments, the product's central data shape.

| | |
|---|---|
| Roles | Software engineer interns, new grads and engineers (Glassdoor reviews, 2024 to 2026) |
| Stack | Unknown |
| Time box | Unknown |
| Deliverable | No take-home reported |
| How it is graded | Unknown |

The Glassdoor interview pages for Reddit describe two LeetCode-style questions of about medium difficulty for an internship, a new-grad loop in which the candidate walks through a problem with an engineer, system design questions that include building a Reddit clone and a recommendation system, and a behavioral question about a challenging project. No page we saw mentions a take-home. The employer's own pages did not state a take-home policy, and we did not find one. Reviews are few per role and some are old.

### Sources

- [Glassdoor interview listing, Reddit](https://www.glassdoor.com/Interview/Reddit-Interview-Questions-E796358.htm), reviews from 2024 to early 2026 (a new-grad report is from late 2025; others undated in snippets), seen via search December 2026, read 2026-12-13 (snippets only, page returned 403): live interview formats, a Reddit-clone design question and a recommendation design question according to the search summary; the search summary found no take-home mention across the set

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/reddit-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

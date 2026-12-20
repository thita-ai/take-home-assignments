---
company: ShareChat
slug: sharechat
reported_format: "Take-home reported once, after several rounds; recent reports describe an online assessment, a low-level design round and a high-level design round"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# ShareChat take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/sharechat](https://thita.ai/take-home-assignments/sharechat?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the comment system for a short-post app. Posts have threaded comments (replies to replies), likes and a delete option. Return a thread view for a post, ordered by a blend of likes and recency, with a limit on reply depth shown.

### Requirements

1. Store comments with parent ids; render a tree to a configurable depth with a 'more replies' marker beyond it.
2. Ordering blends likes and age with a documented formula.
3. Deleting a comment keeps its replies visible with a placeholder.
4. Tests and `NOTES.md` on pagination of very large threads.

### Stretch goals

- Cursor pagination per level.
- Block lists: hide comments from blocked users per viewer.
- Rate-limit commenting per user with an injectable clock.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Tree, depth cut-off and deleted-parent cases |
| Design | Storage, ordering and rendering separate |
| Tests | Deep chains, empty threads |
| Notes | Scale of hot posts |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Practise the three round types reported: DSA, low-level design and high-level design.
2. Write the data model first; threads are trees.
3. Decide what deleted means and test it.
4. Plan for a hot post with a huge thread.
5. Ask when you can expect feedback after any assignment; one candidate reports silence.
6. Check the online test platform's editor in advance.
7. Prepare a short project story for design rounds.

## What candidates report

We found one report of a ShareChat take-home, placed after several technical rounds. Recent reports instead describe an online assessment plus design rounds.

| | |
|---|---|
| Roles | SDE, SDE-1, SDE II |
| Stack | Unknown |
| Time box | Unknown |
| Deliverable | A take-home assignment, in one undated report; coding, low-level design and high-level design elsewhere |
| How it is graded | Unknown |

One reviewer (undated) says that after a data structures round and two technical rounds the company asked for one more
interview as a take-home; after submitting, they got no reply to calls and emails. A 2022 review describes a HackerEarth
test where the problem text in the editor differed from the description. A more recent SDE-1 offer account describes an
online assessment, a low-level design round with a technical lead and a high-level design round.

Caveats: the only take-home report is a single undated Glassdoor review seen as a search snippet; the LeetCode posts did
not load for us (HTTP 403), so their content is also from search snippets. No official ShareChat page describes the
process. Confidence is low.

### Sources

- [Glassdoor: ShareChat software development engineer interview questions (listing)](https://www.glassdoor.co.nz/Interview/ShareChat-Software-Development-Engineer-SDE-Interview-Questions-EI_IE1776417.0,9_KO10,43.htm), seen via search, read 2026-12-13: a 2022 review of a HackerEarth test and rounds, and an undated review of a take-home after technical rounds with no reply after submitting; individual review IDs are not cited because we could not confirm which page holds which claim
- [LeetCode discuss, ShareChat interview experiences (search page)](https://leetcode.com/discuss/interview-experience?query=sharechat), seen via search, read 2026-12-13 (the individual posts returned HTTP 403, so this is from search snippets, undated): SDE-1 loops with an online assessment, low-level design and high-level design rounds, one ending in an offer

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/sharechat-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Swiggy
slug: swiggy
reported_format: "No public take-home report found; reviewers describe a timed machine coding round (low-level design) as a core step"
time_box: "machine coding rounds of 45 minutes to 2 hours reported"
last_reviewed: 2026-12-13
---

# Swiggy take-home assignment

## Practice assignment

*No public take-home has been reported for Swiggy; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/swiggy](https://thita.ai/take-home-assignments/swiggy?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory file system: directories and files with sizes, path-based create, move and delete, a size quota per directory that covers its whole subtree, and a query that lists files under a path by size.

### Requirements

1. Create files and directories by absolute path, creating missing parents; reject duplicates and invalid paths with a clear error.
2. Enforce each directory's quota against the total size of its subtree, including when a subtree is moved in or a file grows.
3. Deleting a directory removes its subtree and keeps every ancestor's size correct.
4. Tests, and `NOTES.md` explaining how you keep subtree sizes up to date and what each operation costs.

### Stretch goals

- Undo the last operation, including a recursive delete.
- `find(path, min_size)` returning matches in a stable order, with a documented tie rule.
- Hard links: two paths, one size, counted once against a quota.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Subtree sizes and quotas stay consistent after every operation, including failed ones |
| Design | Tree, quota accounting and queries modelled separately |
| Tests | Moves across quota boundaries, deletes, duplicate paths |
| Speed | A working version early, polish later |

### Time box

Two hours, in the spirit of a machine coding round (reports range from 45 minutes to two hours).

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Get a working version running within the first 40 minutes; reviewers describe speed as key.
2. Keep subtree sizes as integers and update them in one place.
3. Make a failed operation leave the tree unchanged, and test it.
4. Keep classes small and independent.
5. Practise the reported problems (parking lot, expense splitter, fleet assignment, library system) under a timer; our task is a different domain on purpose.
6. Run your own tests before the end; code that does not run scores poorly.
7. For senior levels, add a design note covering scale and failure.

## What candidates report

We found no first-hand report of a Swiggy take-home as of December 2026. The reported format is a live machine coding round. This page documents it and provides a practice task in that style.

| | |
|---|---|
| Roles | SDE-1 to SDE-4, Android |
| Stack | Candidate's choice in the reports we saw |
| Time box | 45 minutes (Android SDE-1), 90 minutes (SDE-2), 2 hours (SDE-4) |
| Deliverable | Working code for a design problem |
| How it is graded | Unknown; one candidate says speed matters and another says SDE-4 focuses more on design and leadership |

Posts are dated 2021 to 2022, plus one undated Android post, so the format may have moved. Problems reported across years: an auto-assignment system for delivery fleets, a Splitwise-style expense app, a parking lot system and a library management app. One SDE-1 report says the machine coding round was the first and played a crucial role in selection.

### Sources

- [LeetCode Discuss: Swiggy interview experiences](https://leetcode.com/discuss/interview-experience?query=swiggy), read 2026-12-13 (listing; the individual posts returned HTTP 403 to us, so we saw titles and snippets only): SDE3 May 2022 (delivery fleet auto-assignment machine coding), SDE 4 Bangalore August 2021 (two-hour parking lot), SDE-2 Bangalore January 2022 (offer; machine coding), and an Android SDE 1 post (undated; 45-minute library management app)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/swiggy-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Twitter (now X Corp)
slug: twitter
reported_format: "Reports of a roughly 3-hour coding exercise (one dated July 2025), a 3-hour HackerRank take-home (undated), and a front-end task modifying an existing JavaScript project; older reports from 2016 and 2021 describe building a Twitter-style structure or feed"
time_box: "About 3 hours in the more recent reports"
last_reviewed: 2026-12-13
---

# Twitter (X) take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/twitter](https://thita.ai/take-home-assignments/twitter?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory lending desk for a library. A title has a number of identical copies. Members borrow a copy for 14 days, return it, and may place a hold on a title with no free copy. Staff want an overdue report.

### Requirements

1. `checkout(member, title, on)` lends a free copy (due 14 days later) and returns a loan id. Error if no copy is free or the member already has 3 loans.
2. `return_copy(loan_id, on)` closes the loan. If the title has holds, the copy is reserved for the earliest hold (ties by hold id) and that member's next `checkout` of the title uses it.
3. `place_hold(member, title, on)` and `cancel_hold(hold_id)`; a member cannot hold a title they have on loan or already hold.
4. `overdue(on, limit, after=None)` returns up to `limit` open loans past due, most days overdue first, ties by loan id, resuming after the cursor `after`. Pages must not repeat or skip loans even if a loan is returned between two page requests.
5. `remove_member(member)` cancels their holds and fails if they still have open loans.
6. Tests for pagination across a cursor, a return between pages, equal days overdue, hold ordering and removing a member with a hold.

### Stretch goals

- Keep open loans in a heap ordered by due date so `overdue` does not scan or sort everything; compare with the naive version on 100,000 loans.
- Compute the report on demand versus keeping it up to date as loans change, and write a paragraph on when each is better.
- Add renewals that are refused when a hold exists.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Cursor pagination stable under ties and returns |
| Efficiency | Report without sorting everything each time |
| Design | Storage separate from lending rules |
| Tests | Holds, removal, returns between pages and ties |
| Trade-offs | A clear note on read versus write cost |

### Time box

Three hours, matching the most recent report. Use the last 20 minutes for the trade-off note.

### How to submit to yourself

Create ten loans across four members, predict one page of the overdue report by hand and compare with your code.

## How to stand out

1. Time-box yourself to the stated three hours and say what you cut.
2. Build on what exists: if the task modifies an existing project, read it first, run its tests and follow its style.
3. Handle ties and cursors in pagination (if your prompt is a feed, the same applies); they are the usual bug.
4. Explain the trade-off between computing on read and precomputing on write; a system design follow-up is reported in one review.
5. Optimise after you have a correct solution, and say so (one reviewer describes optimising).
6. Do not rely on feedback; one pattern in the reports is silence. Decide how to evaluate your own work.
7. Check your recruiter's current instructions, since the older reports are from before the rename.

## What candidates report

Twitter was acquired and is now X Corp; its reviews on Glassdoor are listed under "X". Reports below mix the Twitter era (up to 2022) and the X era, and we label them by date where
we could. Glassdoor review dates are sometimes inconsistent with the review text, so treat timing as uncertain.

| | |
|---|---|
| Roles | Software engineer, a front-end-focused full-stack role |
| Stack | JavaScript for the front-end report; HackerRank platform in another; otherwise not stated |
| Time box | About 3 hours (a recruiter's estimate in the July 2025 review; a 3-hour limit on HackerRank in another) |
| Deliverable | A coding exercise for a feature the company already runs in production (July 2025); modify an existing JavaScript project to add features or fix bugs (front-end role) |
| How it is graded | Not stated. Several candidates report silence after submitting |

**Recent (X era).** A review dated July 9, 2025 describes a recruiter saying the exercise should take about three hours, a feature that already exists in production, and the candidate finishing and optimising it. An undated review describes a three-hour HackerRank take-home followed by no contact.

**Older (Twitter era).** A 2016 Austin report describes building a simple structure of users, tweets and follower lists. A 2021 London report describes creating a feed. One candidate describes five screens and a homework assignment before an onsite at the San Francisco headquarters.

**Single reports.** The front-end role with a system design follow-up ("how would you build Twitter") and a no-reply rejection.

### Sources

- [Glassdoor interview reviews for X (formerly Twitter)](https://www.glassdoor.com/Interview/X-Interview-Questions-E100569.htm), seen via search 2026-12-13 (the page did not load for our fetcher; snippets mostly undated): a review dated July 9, 2025 describing an exercise of about three hours for a feature already in production; an undated three-hour HackerRank take-home with no reply; an undated front-end-focused full-stack report (modify an existing JavaScript project, then a "how would you build Twitter" design question); a 2016 Austin report and a 2021-dated London report (whose text mentions April 2025) about building a Twitter-style structure or feed; an undated Twitter-era report of five screens and a homework assignment before a San Francisco onsite. Only the July 2025 review carries a clear recent date.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/twitter-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

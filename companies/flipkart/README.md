---
company: Flipkart
slug: flipkart
reported_format: "Timed machine coding round, reported as roughly 90 minutes to write working, object-oriented code, followed by a review discussion; one review calls it similar to a take-home"
time_box: "About 90 minutes (several reports)"
last_reviewed: 2026-12-13
---

# Flipkart take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/flipkart](https://thita.ai/take-home-assignments/flipkart?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a seat-reservation system for a single cinema screen with a hold-then-confirm flow. Users can hold seats for a limited time, confirm them to book, or let the hold expire.

### Requirements

1. Classes for `Screen`, `Seat`, `Hold` and `Booking`, with a clear public API: `hold(user, seats, now)`, `confirm(hold_id, now)`, `release(hold_id)`.
2. A seat cannot be held or booked by two users at once.
3. Holds expire after a configurable time and the seats become available again.
4. Holding several seats is all or nothing.
5. A runnable demo and tests, with time passed in.

### Stretch goals

- Different seat categories with different prices.
- A strategy interface for pricing, so adding a rule changes no existing class.
- Describe what changes when two server instances share one screen.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | All-or-nothing holds; expiry correct at the boundary |
| Design | Small classes, strategy where behaviour varies, no god object |
| Tests | Fake clock tests for expiry and conflict cases |
| Communication | A short design note explaining the classes and extension points |

### Time box

Ninety minutes of building, then thirty minutes explaining your design aloud as if to a reviewer.

### How to submit to yourself

No starter. Pick a language, create your own tests, and time yourself strictly. Then review: could someone add a new pricing rule without touching `Hold`?

## How to stand out

1. Spend the first ten minutes on entities and the public API, then code.
2. Get a runnable end-to-end path early; extra features come after.
3. Write the object-oriented design so a new rule or seat type is an addition, not a modification.
4. Prepare for the follow-up: know why each class exists and what you would do next.
5. Practise the format with a timer on laptop and IDE you will use.
6. Do not claim features you did not build; reviewers read the code.

## What candidates report

Flipkart's closest equivalent is the machine coding round. Many accounts describe a fixed window of around ninety minutes to build working code for a small system, then a follow-up where you explain it. One review likens it to a take-home with a short deadline. Details vary by year and level.

| | |
|---|---|
| Roles | SDE-1, SDE-2, SDE-3 |
| Stack | Your preferred language and IDE on your own laptop (several accounts) |
| Time box | About 90 minutes; one report says upload within that time, with a review the next day |
| Deliverable | Working, runnable, object-oriented code for a small system |
| How it is graded | Reports mention object-oriented design, SOLID principles and design patterns, and a follow-up discussion of your code |

Reported problem themes include a Splitwise-style expense sharing system and a buy-now-pay-later system (SDE-2, January 2026). The follow-up matters: one SDE-3 candidate attributes a rejection to the discussion after the round. Posts are anonymous and span several years.

### Sources

- [Flipkart machine coding round experience, April 2025 (per title), LeetCode Discuss](https://leetcode.com/discuss/post/6683793/flipkart-machine-coding-round-experience-6vfo/), read 2026-12-13 (search snippet only; page returned 403): the round format
- [Flipkart SDE-2 interview experience, January 2026 (per title), LeetCode Discuss](https://leetcode.com/discuss/post/8455829/flipkart-sde-2-interview-experience-jan-o8ngx/), read 2026-12-13 (search snippet only; page returned 403): buy-now-pay-later theme
- [Glassdoor India interview listing, Flipkart](https://www.glassdoor.co.in/Interview/Flipkart-Interview-Questions-E300494.htm), undated review seen via search December 2026, read 2026-12-13 (snippet only; page returned 403): similar to a take-home with a 90-minute upload deadline
- [Flipkart SDE-3 December 2024 (per title), LeetCode Discuss](https://leetcode.com/discuss/interview-experience/6366344/Flipkart-or-SDE-3-or-Banglore-or-December-2024-Reject), read 2026-12-13 (search snippet only; page returned 403): rejection attributed to the follow-up discussion

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/flipkart-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

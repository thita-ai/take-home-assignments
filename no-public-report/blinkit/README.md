---
company: Blinkit
slug: blinkit
reported_format: "No public take-home for recent SDE loops; reports describe DSA, low-level design and culture rounds, with older mentions of a 120-minute assignment and machine coding"
time_box: "unknown; one older report mentions a 120-minute assignment"
last_reviewed: 2026-12-13
---

# Blinkit take-home assignment

## Practice assignment

*No public take-home has been reported for Blinkit; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/blinkit](https://thita.ai/take-home-assignments/blinkit?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Design and implement the allocation core of a quick-commerce store: a dark store has stock per product, customers place orders, and a rider is assigned to each packed order. Use any language, about three hours, in-memory.

### Requirements

1. `Inventory.reserve(order)` reserves all lines atomically or none; on a shortfall it raises a specific error naming the products.
2. `confirm`/`release` convert or return a reservation; reservations expire after a timeout using an injected clock.
3. `assign_rider(order)` picks the free rider with the fewest deliveries so far, tie broken by rider id, through a swappable strategy interface.
4. Concurrency note: describe what would go wrong if two orders reserve the last unit at once and how you would stop it in a database.
5. Tests and a README with a class diagram in text.

### Stretch goals

- Add a second strategy (nearest rider by a distance function) and show swapping.
- Add partial fulfilment as an opt-in per order.
- Write a randomised test: total stock plus reserved plus sold stays constant.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Atomic reservation, expiry, no double allocation |
| Design | Strategy interface; no hard-coded policy |
| Tests | Shortfall, expiry boundary, tie-breaking |
| Communication | Concurrency story and diagram |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- a two-line order where line two is short reserves nothing;
- a reservation expires exactly at the timeout, not before;
- two free riders with equal load: the lower id wins;
- swapping the assignment strategy needs no change in the order code;
- stock invariant holds in a random test.

## How to stand out

1. Ask the recruiter what round formats exist for your level. Recent reports show DSA, design and culture rather than a take-home.
2. Prepare low-level design with real examples: reports mention a notification system and a food order tracker.
3. Practise resume deep dives: one SDE-2 report puts them in round one.
4. Write clean small classes with interfaces; design rounds are discussions, so be ready to change a requirement live.
5. Think in terms of stock, time and capacity: quick-commerce problems revolve around scarce inventory and fast fulfilment (our inference).
6. For frontend-leaning roles, prepare JavaScript polyfills, as one 2025 report mentions Promise.all.
7. Prepare for a culture round: ownership, speed, handling ambiguity.

## What candidates report

Recent Blinkit (Eternal) SDE reports describe DSA, LLD or system design and a cultural round, not a take-home. Older Naukri Code360 posts mention a 120-minute take-home assignment and machine coding questions. We say plainly that format is unconfirmed. The practice task is generic.

| | |
|---|---|
| Roles | SDE-1 backend, SDE-2 and older SDE reports |
| Stack | Not specified; one 2025 report included a Promise.all polyfill for a frontend-flavoured round |
| Time box | 120 minutes in an older assignment report; others unspecified |
| Deliverable | Live design discussion and code; older reports mention a take-home |
| How it is graded | Unknown |

**What is reported (recent).** 2026 backend SDE-1 posts describe three rounds: DSA, then LLD or system design (a notification system; a food delivery order tracker), then a cultural fitment round. One author calls the design round a discussion, not a coding round. A June 2026 SDE-2 post lists DSA plus resume deep dive as round one and ends in rejection.

**What is reported (older).** Naukri Code360 posts mention a take-home assignment lasting 120 minutes, and an AmbitionBox page mentions a shopping cart machine coding round, though it does not clearly attribute it to Blinkit.

### Sources

- [LeetCode Discuss posts for Blinkit](https://leetcode.com/discuss/interview-experience?query=Blinkit), seen via search snippets 2026-12-13; the search page is linked, not the individual posts, and none was re-opened. Posts reported: a Blinkit SDE-1 backend off-campus post (undated) describing a three-round backend loop, and a Blinkit SDE 2 post from June 2026 describing a DSA and resume deep-dive round
- [Blinkit interview experiences (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/blinkit), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): older reports including a take-home assignment mention
- [Blinkit SDE1 interview questions (AmbitionBox)](https://ambitionbox.com/interviews/blinkit-interview-questions/sde1), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): machine coding style question, company attribution unclear

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/blinkit-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

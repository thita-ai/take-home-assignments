---
company: Cars24
slug: cars24
reported_format: "Live machine-coding rounds, mostly frontend (a stopwatch app, a click-order colour-reset UI, a 30-minute CodeSandbox round); no take-home found"
time_box: "About 30 minutes for one reported round; otherwise unknown"
last_reviewed: 2026-12-13
---

# Cars24 take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/cars24](https://thita.ai/take-home-assignments/cars24?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory auction service for used cars. Dealers place bids on a listing during an auction window. Rules: bids must beat the current highest bid by a minimum increment, a dealer cannot outbid themselves, and a bid in the last two minutes extends the auction by two minutes (anti-sniping).

### Requirements

1. `create_listing(id, reserve_price, start, end)` and `place_bid(listing_id, dealer_id, amount, now)`.
2. Typed errors for: auction not open, bid too low, bidding against yourself, unknown listing.
3. Anti-sniping extension as described, capped at a total number of extensions that you choose and document.
4. `close(listing_id, now)` returns the winner and price, or "reserve not met".
5. `bid_history(listing_id)` in order, including rejected bids with their reasons.
6. Tests at the exact start, end and extension boundaries.

### Stretch goals

- A maximum-bid (proxy) feature where the system bids on your behalf up to a limit.
- A thin read-only HTTP layer using only the standard library.
- A simple text UI in the terminal that replays an auction log.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Rules | Every rule has a test, including the boundaries |
| State | One place decides whether a bid is valid |
| Time | Time is injected; no sleeping in tests |
| Design | Clear separation of model, rules and any I/O layer |
| Notes | Says how concurrent bids would be serialised |

### Time box

Two hours of building, which mirrors the short rounds candidates report, plus thirty minutes for notes.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask the role's track first. The reports we found are frontend-heavy; a backend role may differ.
2. For a live UI round, practise building small components from scratch in a bare sandbox, with state kept simple.
3. Talk while you build. Reports say interviewers look at structure and state management, which are easiest to judge when explained.
4. Do the core first, then edge cases such as timers cleaning up and rapid repeated clicks.
5. Keep time and ordering out of the UI logic so it can be tested.
6. After the first round, be ready for a deeper technical round; one report ended in round three.

## What candidates report

We found no public report of a take-home project at Cars24. What candidates describe is a machine-coding round done live, and nearly all of those accounts are for frontend roles. The practice task here is original and aimed at the backend side: a used-car auction.

| | |
|---|---|
| Roles | Frontend and React Native SDE roles in most reports; a senior engineer in Gurgaon and an SDE-2 report also exist |
| Stack | React and TypeScript in one report; CodeSandbox for a React Native round |
| Time box | About 30 minutes for the React Native round; others not stated |
| Deliverable | A small working UI, built while the interviewer watches |
| How it is graded | One report says code structure, state management and overall implementation |

A Glassdoor review from 2025 describes a machine-coding round where the candidate built a stopwatch app, judged on structure, state handling and the overall implementation. A 2024 Naukri account describes a UI task in which coloured boxes must revert in click order with a one-second delay. A LeetCode post for an SDE1 React Native role describes a first round of about 30 minutes in CodeSandbox over a video call, and a rejection in round three. We found no detailed backend machine-coding account.

### Sources

Note: Glassdoor returned HTTP 403, so Glassdoor claims come from search snippets we could not open in full. We do not link individual reviews because we could not confirm which one holds which claim; Glassdoor is cited as interview listings, seen via search in December 2026. Review dates are given where a snippet showed one and are otherwise undated.

- [Cars24 interview experiences, Naukri Code360](https://www.naukri.com/code360/interview-experiences/cars24), undated, seen via search 2026-12-13 (snippet only): index of candidate accounts, including the colour-reset UI task
- [Cars24 SDE1 React Native Bengaluru, LeetCode Discuss](https://leetcode.com/discuss/interview-experience/4165763/Cars24-or-SDE1-React-Native-or-Bengaluru-Rejected-in-Round-3/), undated, seen via search 2026-12-13 (snippet only): CodeSandbox machine-coding round of about 30 minutes
- [Glassdoor listing: CARS24.com interview review (stopwatch app), Glassdoor](https://www.glassdoor.ie/Interview/CARS24-com-Interview-Questions-E1316104.htm), review date not shown in the snippet, seen via search 2026-12-13 (snippet only; page returned 403): stopwatch machine-coding task and what was evaluated

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/cars24-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

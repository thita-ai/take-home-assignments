---
company: Gojek
slug: gojek
reported_format: "Take-home coding assignment after a phone screen, then a review call and onsite rounds; Android candidates report a mobile app assignment"
time_box: "about a one-week window (Jakarta, January 2024); more than 8 hours of work in one 2021 Bengaluru rejection; shorter windows in older Android reports"
last_reviewed: 2026-12-13
---

# Gojek take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/gojek](https://thita.ai/take-home-assignments/gojek?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small library that routes service requests (ride, food, parcel) to the right handler, with a per-service rate
limit and a fallback when a handler is unavailable. Pure Python, no framework.

### Requirements

1. A registry of handlers by service name; unknown services raise a clear error.
2. A token-bucket rate limit per user and per service, with an injectable clock for tests.
3. A fallback chain: if the primary handler raises, try the next, and report which one answered.
4. Tests for each rule and `NOTES.md` describing trade-offs.

### Stretch goals

- Circuit breaker that stops calling a failing handler for a cool-down.
- Metrics counters you can read back in tests.
- Describe how this would run across many instances.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Limits and fallbacks behave under repeated calls |
| Design | Clock, handlers and limits are injectable |
| Tests | Deterministic, no sleeping |
| Notes | Failure modes named |

### Time box

Four hours.

### How to submit to yourself

There is no starter for this company. Create `solution/` with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

## How to stand out

1. Make time injectable so tests never sleep.
2. Pick one clear interface and keep it small.
3. Write the review-call answers in your notes: why this design, what you would change.
4. Mention how the service would degrade when a downstream handler is slow.
5. If the role is mobile, ship a README with build steps and a screenshot.
6. Track your hours honestly; one 2021 report spent 8+ hours and got a plain rejection.
7. Ask about expectations and the real start date before starting.

## What candidates report

Several anonymous reviews describe a take-home coding assignment at Gojek, usually after a recruiter or phone screen.
Reports span 2018 to 2024 (most detailed ones 2021 and 2024) and several cities, so the process may have changed. We found
nothing from Gojek itself and none of the pages could be read in full.

| | |
|---|---|
| Roles | Software engineer (Jakarta and Bengaluru), Android engineer, ML and data roles |
| Stack | Not stated for general roles; an Android app for mobile roles; one data scientist review says to improve model performance on existing code with a one-page summary |
| Time box | About a one-week window (Jakarta, January 2024); 8+ hours of work in a 2021 Bengaluru ML/Big Data rejection; shorter windows in older Android reports |
| Deliverable | Working code, then a review call with an engineer in one report |
| How it is graded | Unknown; one candidate got no feedback after a long effort, while the 2024 Jakarta candidate called the process transparent and fair |

Other rounds reported alongside it: a technical phone screen, a pair programming round, a bar raiser and system design
rounds. A 2024 SDE2 post on LeetCode (readable only as a snippet) says to start the assignment only once the interview
process begins, and that the candidate had to push back when it arrived late.

### Sources

- [Glassdoor interview listing for Gojek, Glassdoor](https://www.glassdoor.com/Interview/Gojek-Interview-Questions-E1282114.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): a January 2024 Jakarta software engineer loop with a take-home due in about a week and described as transparent and fair; a 2021 Bengaluru ML/Big Data candidate who spent more than 8 hours and was rejected without feedback; a data scientist take-home on improving model performance; take-home, review call, pair programming and system design (Android engineer; a Bengaluru review from June 2021)
- [LeetCode discuss: GoJek / GoTo SDE2 interview experience 2024](https://leetcode.com/discuss/post/5129060/gojek-goto-sde2-interview-experience-202-enuv/), read 2026-12-13 (page returned 403 when fetched, snippet only; 2024 per its title): start the assignment only once the interview begins

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/gojek-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

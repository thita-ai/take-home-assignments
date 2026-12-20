---
company: BrowserStack
slug: browserstack
reported_format: "Product-related machine-coding assignments (e.g. browser-control web services, a log streamer), then manager rounds; reports span 2015 to 2026"
time_box: "about two hours per assignment in a 2017 report (search snippet); other time limits unknown"
last_reviewed: 2026-12-13
---

# BrowserStack take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/browserstack](https://thita.ai/take-home-assignments/browserstack?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a test-session scheduler. Customers submit test runs that each need one device of a given type (browser plus version, or phone model). A pool of devices has limited capacity. Allocate sessions fairly, queue what cannot run, and free devices when sessions end.

### Requirements

1. Allocate the oldest queued request that fits an available device.
2. One customer cannot hold more than a configured number of devices at once.
3. Sessions have a timeout and are released automatically with an injectable clock.
4. Tests and `NOTES.md` on fairness and on how to shard the pool.

### Stretch goals

- Priority tiers with a starvation guard.
- A tiny JSON-over-HTTP front using only the standard library.
- A report of queue wait times from a simulated hour.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No device double-booked, limits hold |
| Design | Pool, queue and clock separate |
| Tests | Timeouts, fairness, saturation |
| Product sense | Notes name what customers would notice |

### Time box

Four hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Use the product's own domain in your thinking: devices are scarce and customers wait.
2. Make time injectable so timeouts test instantly.
3. Be ready to answer 'how could this be better' with specifics.
4. Show a small integration between backend and frontend if the brief asks for both.
5. Prepare to discuss a project of your own; one report spent a round on it.
6. Practise machine coding in a limited window.
7. Check whether internet access is allowed and say what you looked up.

## What candidates report

BrowserStack candidates describe assignments tied to the product's own problems, followed by in-person or machine-coding interviews. Reports span 2015 to 2026 and locations differ. We found no BrowserStack page describing the process.

| | |
|---|---|
| Roles | Software engineer, SDE 1, fresher |
| Stack | Backend assignment with basic frontend integration, then a frontend assignment (2024 report) |
| Time box | Two assignments of 2 hours (2017, search snippet); unknown elsewhere |
| Deliverable | Working code; discussion of how it could be better |
| How it is graded | Unknown; one 2023 write-up says the company focuses on development skills over DSA |

A GeeksforGeeks Mumbai write-up (page last updated 21 October 2024; interview date not given) describes two machine-coding
rounds: build four small web services that start and close a browser, return the last visited URL and clear browser data
without using automation tools, then a `tail -f`-style log streamer that pushes new lines to clients over WebSockets. A 2025
SDE candidate (LeetCode post, search result only) says the first assignment was related to the product, internet access was
allowed, and the follow-up asked how it could have been done better. A 2026 report describes a first round centred on
current projects with no DSA or language questions (search result only).

### Sources

- [GeeksforGeeks: BrowserStack (Mumbai) interview experience](https://www.geeksforgeeks.org/?p=361475), read 2026-12-13, page last updated 21 Oct 2024, interview date not given: two machine-coding rounds (browser-control services; log streamer)
- [LeetCode discuss: BrowserStack interview experience, SDE 1](https://leetcode.com/discuss/post/6456126/browserstack-interview-experience-sde-1-qk5f2/), read 2026-12-13 (page did not load; claim from a search result; 2025 per the result): product-related first assignment, internet allowed
- [Glassdoor interview reviews for BrowserStack, seen via search, 2017 and later](https://www.glassdoor.com/Interview/BrowserStack-Interview-Questions-E894257.htm), read 2026-12-13 (listing page; individual reviews not opened): assignments related to BrowserStack problems, about two hours each
- [Medium: BrowserStack interview experience](https://medium.com/%40ritinema23/browserstack-interview-experience-87eadadc7569), read 2026-12-13 (page blocked our fetch; search result only; 2023 per the result): development-focused process

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/browserstack-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

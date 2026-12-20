---
company: Twitch
slug: twitch
reported_format: "Candidate reports and a prep guide describe a recruiter screen, a timed online coding assessment (reportedly CodeSignal), a technical phone screen and a loop of four to five interviews with a Bar Raiser; no take-home found"
time_box: "Reported: online assessment of two to three questions; phone screen 45-60 minutes; loop rounds 45-60 minutes each; varies by report"
last_reviewed: 2026-12-13
---

# Twitch take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/twitch](https://thita.ai/take-home-assignments/twitch?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a chat moderation and stats engine for a live stream. Messages arrive in order with a timestamp, user, text and optional badge (`subscriber`, `moderator`). The engine enforces slow mode, filters banned words, and tracks the most used emotes in a sliding window.

### Requirements

1. Slow mode: a non-moderator may post at most one message every N seconds; moderators are exempt. Rejected messages return a reason and the seconds to wait.
2. Banned words: case-insensitive whole-word matching, with a result of `allowed`, `masked` or `blocked` set by a rule.
3. Emote counts: an emote is a token like `:wave:`; keep counts for the last W seconds and return the top K, ties broken alphabetically.
4. Time is always an input; the engine never reads the clock.
5. Memory stays bounded: old messages leave the window and per-user state is cleaned up.
6. Messages that arrive out of order beyond a tolerance are rejected with a clear error.
7. Tests for each rule, including timestamps exactly on the boundary.

### Stretch goals

- Viewer-count tracking from join and leave events, with the peak in a window.
- Per-channel rule overrides.
- Throughput note: what changes at a million messages a minute.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Boundaries and exemptions behave exactly as specified |
| Data structures | Sliding window with a deque or bucketed counts, not rescanning everything |
| Boundedness | State does not grow without limit |
| Tests | Boundary timestamps and ties covered |
| Write-up | Honest about what breaks at scale |

### Time box

Three hours.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Confirm the format with your recruiter, since reports vary and none we found describes a take-home.
2. Practise timed problems on graphs, dynamic programming and sliding windows, which one guide says appear in the phone screen.
3. Rehearse low-level design questions: model the classes, then write the code.
4. If your loop uses Amazon-style behavioural questions, prepare stories in the same format you would for any large employer, but check with the recruiter that they apply to Twitch.
5. Think aloud and state complexity after every solution.
6. Learn the product: chat, emotes, moderation and live viewer counts make good examples in answers.
7. For senior roles, practise one real-time system design with fan-out and backpressure.

## What candidates report

We found no public report of a take-home for Twitch engineering roles. What candidates describe is a timed online assessment followed by live interviews. Twitch is part of Amazon, and one prep guide says Amazon's Leadership Principles shape the questions, but we kept to sources about Twitch itself and did not import Amazon's loop. Everything here is anonymous reports and a third-party guide; Twitch has not published its process that we found.

| | |
|---|---|
| Roles | Software engineers at several levels; senior candidates report system design |
| Stack | Choose a language; questions are often framed around Twitch scenarios such as chat messages or viewer counts |
| Time box | Online assessment, reportedly two to three questions; one review says an object-oriented coding question in a two-hour window; phone screen 45-60 minutes |
| Deliverable | Working code in timed sessions |
| How it is graded | Guide: data structures and algorithms, problem solving and code quality, then coding, design and behaviour in the loop |

A third-party guide lists a recruiter screen of about 30 minutes, a timed CodeSignal assessment with two to three questions and a work-style survey, a hiring manager conversation, a technical phone screen with live coding, and a loop of four to five rounds that mix coding, system design for senior candidates, low-level design and behaviour. It says a Bar Raiser from outside the team has strong influence on the decision. Glassdoor snippets mention LeetCode-style medium questions, an assessment with one object-oriented coding question in a two-hour window, and a virtual onsite with four interviewers in a 2021 San Francisco report. Timelines in the reports run from about one week to two months.

We found no public report of a take-home as of December 2026.

### Sources

- [What Is the Twitch Interview Process Like?, DesignGurus](https://www.designgurus.io/answers/detail/what-is-the-twitch-interview-process-like-round-by-round), undated, read 2026-12-13: stages, assessment, loop composition, Bar Raiser (third-party)
- [Glassdoor interview listing for Twitch, Glassdoor](https://www.glassdoor.com/Interview/Twitch-Interview-Questions-E639426.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): LeetCode-style medium question reports (Software Development Engineer); online assessment with an object-oriented coding question; virtual onsite and phone screen reports (Software Engineer II)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/twitch-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

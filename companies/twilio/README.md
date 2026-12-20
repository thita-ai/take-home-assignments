---
company: Twilio
slug: twilio
reported_format: "Mixed: timed HackerRank-style online assessments are reported most often; one review describes a heavy take-home coding exercise"
time_box: "Online assessments of roughly 50 to 90 minutes (reviews); take-home length unknown"
last_reviewed: 2026-12-13
---

# Twilio take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/twilio](https://thita.ai/take-home-assignments/twilio?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small library that sends messages through an unreliable provider. A `send(message)` call can succeed, fail temporarily or fail permanently. Your library retries temporary failures with backoff, never retries permanent ones, respects a per-second rate limit and records the final status of every message.

### Requirements

1. A `Sender` class that takes a provider object with a `deliver(message)` method, a clock and a sleep function you can fake in tests.
2. Retry on temporary errors up to a maximum count with exponential backoff and a cap.
3. Never send the same message id twice successfully; calling `send` again returns the stored result.
4. A status record per message: queued, sent, failed, with attempt count.
5. Tests that use a fake clock, not real sleeping.

### Stretch goals

- A per-destination rate limit so one number cannot be flooded.
- Jitter on the backoff, with a seeded generator so tests stay deterministic.
- A callback hook for delivery receipts that arrive later and out of order.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No double sends; permanent errors are not retried |
| Design | Provider, clock and sleep injected; retry policy is a small separate object |
| Tests | Tests run instantly on a fake clock and cover receipt ordering |
| Communication | Notes explain the backoff numbers and what happens on a crash mid-send |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this one. Create your own `tests/` folder with `unittest`, standard library only, and run `python3 -m unittest discover -s tests -v`. Read your notes aloud as if explaining to a reviewer on a call.

## How to stand out

1. Ask what the invitation says about language and tools before choosing; reports are too thin to guess.
2. Make time and randomness injectable. Tests that sleep are a red flag to reviewers.
3. Treat idempotency as a feature: say what a repeated send returns.
4. Write down the failure modes you chose to ignore, such as a crash between delivery and recording.
5. For the online assessments reviews mention, practise a timed LRU cache and standard array and string problems.
6. If a review conversation follows, be ready to defend your retry numbers with a reason, not a guess.

## What candidates report

Candidate reviews for Twilio mostly describe timed online assessments. A take-home appears in at least one review, described as heavier than usual, with no detail we can verify. This page reports that honestly and gives a generic practice task.

| | |
|---|---|
| Roles | Software engineers (anonymous Glassdoor reviews, undated) |
| Stack | Unknown for the take-home; assessments mention LRU cache, React and algorithm problems |
| Time box | About 50 to 90 minutes for online assessments; unknown for the take-home |
| Deliverable | Working code; for the take-home, unknown |
| How it is graded | Unknown. Some reviewers report rejection or silence even after a full score on a screen |

One review describes a take-home coding exercise as much heavier than typical and a drawn-out process with several recruiters before a rejection without feedback. Other reviews describe HackerRank screens and live coding. We read search snippets only, the review pages would not open for us, and the reviews span several years with dates we could not see, so we cannot tie each claim to one review. An aggregate rating on Glassdoor rests on very few interviews and we do not use it.

### Sources

- [Glassdoor interview reviews for Twilio](https://www.glassdoor.com/Interview/Twilio-Interview-Questions-E410790.htm), software engineer roles, seen via search 2026-12-13, review dates unknown, individual pages return 403 so were not opened: one review describing a take-home as heavy followed by a rejection without feedback; others describing HackerRank-style screens of roughly 50 to 90 minutes, LRU cache and LeetCode-style questions, and a small React task

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/twilio-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

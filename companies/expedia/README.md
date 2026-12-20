---
company: Expedia
slug: expedia
reported_format: "A take-home reported in one February 2025 Seattle internship review (task unknown); for engineers, a 75-minute online assessment with 4 LeetCode-style problems, medium-level HackerRank-style problems, and a hotel reservation system design question"
time_box: "75 minutes for the online assessment in one July 2023 review; no time box for the intern take-home"
last_reviewed: 2026-12-13
---

# Expedia take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/expedia](https://thita.ai/take-home-assignments/expedia?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a loyalty-points wallet. Members earn points in batches; each batch has an amount and a validity window that is half-open: usable from `earned_on` (inclusive) to `expires_on` (exclusive). A redemption spends points from the batches that expire soonest first. A member's balance must never go negative.

### Requirements

1. `earn(member, points, earned_on, expires_on)` adds a batch and returns a batch id; reject non-positive points and empty windows.
2. `balance(member, on)` returns the points usable on a given date (batches whose window contains that date, minus what has been spent from them).
3. `redeem(member, points, on)` spends points from the soonest-expiring usable batches first and returns a redemption id, or raises if the balance on that date is insufficient. A partial spend of a batch leaves the remainder usable.
4. `reverse(redemption_id)` returns the points to the batches they came from; reversing twice is an error. A reversal of points whose batch has since expired restores them but they are not usable.
5. Tests: a batch used on its last valid day and not on its expiry day, a redemption that spans two batches, a reversal after expiry, and a double reversal.

### Stretch goals

- Two concurrent `redeem` calls for the last points: use a lock and prove with a test that the balance never goes negative.
- Support a pending-redemption queue that is filled automatically when a new batch is earned.
- Sketch (in prose) how this would split across a database, a cache and a statement service.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Balance never negative; window boundaries right |
| Data model | Batches and spend records chosen deliberately |
| Concurrency | Thought about, tested if built |
| Tests | Boundaries, partial batches and reversal covered |
| Design thinking | The prose sketch names real trade-offs |

### Time box

Three hours for the code, plus 30 minutes for the prose sketch.

### How to submit to yourself

Explain to a friend why a batch is usable on its last day but not on its expiry day. If they get confused, your window rule needs a clearer name.

## How to stand out

1. Define date windows as half-open once, name the rule in the README and test its boundaries.
2. For the timed test, practise four problems in 75 minutes, easiest first.
3. For design (a hotel reservation prompt is reported), start with what must never happen (overselling), then the data model, then scale.
4. Raise concurrency yourself before you are asked: two people taking the last room, or the last points.
5. If you are an intern candidate, expect a take-home before interviews and ask what the deliverable is.
6. Keep the README short but specific: assumptions, structure, trade-offs.
7. Do not trust a single review's problem list; practise the patterns (intervals, arrays, strings, greedy) instead of memorising titles.

## What candidates report

This page is about Expedia Group, the online travel company. Reports are a mix of one intern take-home (February 2025, task unknown) and timed online tests for software engineers. We found no official description, and the strongest source is a single anonymous intern review.

| | |
|---|---|
| Roles | Software engineering intern (take-home), software engineer (online assessment) |
| Stack | Not stated |
| Time box | 75 minutes for the online assessment; not stated for the intern take-home |
| Deliverable | Solutions to timed coding problems; for interns an unspecified take-home before behavioural and technical interviews |
| How it is graded | Not stated |

**What recurs.** A coding screen early, then behavioural and technical interviews, then a hiring manager call. A Seattle intern report (February 2025) says the process began with a take-home assignment, followed by behavioural and technical interviews, a hiring manager call and an offer.

**What is a single report.** The July 2023 review that lists four problems (named, in our snippet, with short titles such as closest colour, reaching points, missing string, maximum score and minimum health), and the hotel reservation system design prompt.

**What we could not find.** The content of the intern take-home.

### Sources

- [Jointaro: Expedia Group software engineering intern, Seattle, February 2025](https://www.jointaro.com/interviews/companies/expedia-group/experiences/software-engineering-intern-seattle-wa-february-8-2025-declined-offer-positive-2ab753fd), February 2025, read 2026-12-13 (search snippet only; the page returned a rate-limit error): take-home, then behavioural and technical interviews, then a hiring manager call. A Glassdoor intern listing repeats the sequence. The only take-home report found; intern-only.
- [Glassdoor interview listing for Expedia, Glassdoor](https://www.glassdoor.com/Interview/Expedia-Group-Interview-Questions-E9876.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): the intern process. A 2026 intern report found by search describes two back-to-back interviews of about 50 minutes with LeetCode-style questions (software engineering intern; snippet only, undated); a review dated July 2023 with a 75-minute assessment of four problems; HackerRank-style problems (undated); a hotel reservation system design prompt (undated)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/expedia-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

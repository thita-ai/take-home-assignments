---
company: InMobi
slug: inmobi
reported_format: "No public take-home report found; reviewers describe an online assessment of data structure problems and algorithm-heavy interviews"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# InMobi take-home assignment

## Practice assignment

*No public take-home has been reported for InMobi; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/inmobi](https://thita.ai/take-home-assignments/inmobi?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small ad-selection service in memory. Campaigns have a bid, a daily budget and targeting rules (country, platform). Given a request, return the highest-eligible campaign, charge its budget, and stop serving it when the budget is spent.

### Requirements

1. Eligibility by country and platform, with a clear rule for ties.
2. Budget accounting that never overspends, even for a burst of requests.
3. A frequency cap per user per campaign.
4. Tests plus `NOTES.md` about how you would shard this and cache hot campaigns.

### Stretch goals

- Second-price auction rule, with a documented rounding policy.
- Pacing: spread a budget evenly through the day.
- A replay script that runs a request log and reports spend and fill rate.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No overspend, deterministic tie-breaks |
| Design | Selection, budget and caps separate |
| Tests | Burst and boundary cases |
| Notes | Honest scaling plan |

### Time box

Four hours. This is our choice; no InMobi time limit is reported.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Say how you break ties before anyone asks.
2. Test the budget boundary exactly: the last affordable request and the first unaffordable one.
3. Keep selection logic pure so it is easy to test.
4. Explain how caching affects budget accuracy; reviewers who discuss persistence and caching will probe it.
5. Practise the timed algorithm questions reviewers mention: scheduling and graphs.
6. Time yourself on three problems in one sitting, as one report describes.
7. Write what you simplified.

## What candidates report

We found no public report of a take-home for InMobi software engineers as of December 2026. Reviews describe an online assessment and algorithm-focused interviews, so this page says so plainly and offers a generic practice task for an ad-tech style backend role.

| | |
|---|---|
| Roles | Software engineer (Bengaluru reports) |
| Stack | Unknown |
| Time box | Unknown; no take-home found. The practice task's four hours is our choice |
| Deliverable | Online assessment of three data structure and algorithm problems (one report) |
| How it is graded | Unknown |

Reports mention hard data structure problems in a late-2025 Bengaluru loop, a minimum-meeting-rooms style scheduling question and a course-scheduling graph question in 2024, and a system design discussion about persistence and caching. Reports span many years and are anecdotal.

### Sources

- [Glassdoor interview reviews for InMobi, software engineer, seen via search, December 2026](https://www.glassdoor.co.in/Interview/InMobi-Interview-Questions-E373348.htm), read 2026-12-13 (listing page; we could not open reviews): a late-2025 Bengaluru loop with hard algorithm questions, two 2024 reviews on scheduling and graph questions, and an undated review on persistence and caching
- [Dataford: InMobi software engineer experiences](https://dataford.io/interview-guides/inmobi/software-engineer/experiences), read 2026-12-13 (undated; the page returned HTTP 429 so we saw a search snippet only): an online assessment of three DSA problems

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/inmobi-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

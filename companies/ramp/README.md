---
company: Ramp
slug: ramp
reported_format: "Reports conflict: some mention a take-home after the recruiter screen, a third-party guide describes a CodeSignal assessment and live rounds"
time_box: "unknown; a CodeSignal assessment of 90 minutes is reported by one guide"
last_reviewed: 2026-12-13
---

# Ramp take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/ramp](https://thita.ai/take-home-assignments/ramp?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a hold-queue engine for a library. Each title has a number of copies. Members place holds; when a copy is returned it goes to the first waiting member, who then has a fixed number of days to collect it before it passes to the next in line. Given a stream of events (hold placed, copy returned, hold collected, hold cancelled, day passed), the engine reports each hold's state: waiting at a position, ready for pickup until a date, collected, expired or cancelled. You choose the language and layout; a Python skeleton is not provided for this one, so start with a data model and tests.

### Requirements

1. Holds are served first come, first served per title; a member can hold a title only once at a time.
2. A returned copy goes to the earliest waiting hold and starts its pickup window; with no one waiting, it goes back on the shelf.
3. A hold not collected by the end of its window expires and the copy passes to the next waiting hold.
4. Replayed events (same event id) are ignored; events for a finished hold are rejected with a clear error.
5. `NOTES.md`: how you would keep this correct if two returns for the same title arrive at the same moment.

### Stretch goals

- Priority holds: a member flagged as priority jumps ahead of the queue but never ahead of a hold that is already ready for pickup.
- An event log from which every hold's state can be rebuilt.
- Report each waiting member's position and an estimated pickup date.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Ordering, expiry and replays handled exactly |
| Modelling | Rules are data; states are explicit |
| Tests | Tabular tests of event sequences and their resulting states |
| Communication | Notes on concurrency and what would be stored |

### Time box

Four hours.

### How to submit to yourself

Run your own tests (`python3 -m unittest` if you pick Python), then reread the rubric and mark where each row is evidenced in your code or notes.

## How to stand out

1. Ask whether the spec is underspecified on purpose; reports describe an intentionally open practical round.
2. Name states explicitly. A state machine is easier to review than flags.
3. If your stretch work touches fees or fines, treat money as integers with a currency.
4. Make replays harmless, since events arrive twice in real systems.
5. Keep the first version small and extend it in clearly separate commits.
6. For a CodeSignal-style test, practise progressive problems where each level reuses the last design.
7. Check which stack matters for your team; a frontend loop and a backend loop differ.

## What candidates report

Ramp, the corporate card and spend-management company, has no official public description of its engineering assessment, and the accounts we found disagree. Some candidate snippets describe a take-home after the recruiter screen; a third-party guide describes a CodeSignal test and says the take-home pattern is folded into live rounds. Confidence is low: all of this is third-party or undated.

| | |
|---|---|
| Roles | Software engineer, including frontend and mobile |
| Stack | Not stated for the assessment; Ramp's engineering blog (undated, about 2021 or later) describes Python, TypeScript with React, and Elixir for the real-time authorisation engine |
| Time box | A 3-day deadline in one paywalled snippet we could not verify; a 90-minute CodeSignal assessment per one guide |
| Deliverable | Reported tasks include a React challenge, fixing independent bugs, an Android transactions list and a JSON rendering problem (snippets only) |
| How it is graded | The guide says correctness and readable code for the CodeSignal test; otherwise unknown |

The FinalRound AI guide (undated, refers to 2026) describes a 90-minute CodeSignal problem with four progressive levels that extend the same system, a live technical screen, and a virtual onsite of three to four rounds: practical coding (75 to 90 minutes) on an underspecified problem, product coding (60 to 75 minutes) on a Ramp-style scenario such as expense categorisation or card limits, system design (60 to 75 minutes) with attention to idempotency, reconciliation or authorisation, and a behavioural round. It says the take-home pattern "is effectively compressed" into the live coding round rather than assigned separately, and that some candidates get a capture-the-flag puzzle instead. Snippets of Glassdoor and Jointaro reports describe take-home variants. We could not reconcile the two, and the Jointaro page would not load for us (HTTP 429), so we only know its title and its October 2024 URL date.

### Sources

- [Ramp interview process (FinalRound AI)](https://www.finalroundai.com/blog/ramp-interview-process), read 2026-12-13, page undated (refers to 2026): CodeSignal format, onsite rounds, take-home folded into live coding; third-party blog
- [Ramp interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Ramp-Interview-Questions-E4211228.htm), seen via search snippets, undated, read 2026-12-13: take-home variants reported by candidates; we could not confirm which review says what
- [Ramp software engineer report (Jointaro)](https://www.jointaro.com/interviews/companies/ramp/experiences/software-engineer-san-francisco-ca-october-1-2024-no-offer-neutral-069a4208/), October 2024 per the URL, seen via search snippet only (page returned HTTP 429), read 2026-12-13: candidate report
- [Ramp frontend interview guide (GreatFrontEnd)](https://www.greatfrontend.com/interviews/company/ramp/questions-guides), seen via search snippet, undated, read 2026-12-13: frontend-specific prep
- [Elixir at Ramp (Ramp builders blog)](https://builders.ramp.com/post/elixir-at-ramp), read 2026-12-13, undated (a tweet it links is from February 2021, so roughly 2021 or later): Elixir for the real-time authorisation engine and risk platform, Python for the largest backend service, TypeScript with React for the frontend

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/ramp-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

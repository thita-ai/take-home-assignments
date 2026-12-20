---
company: Cisco
slug: cisco
reported_format: "Mixed: a recent report of a roughly 3-hour AI-assisted full-stack take-home, plus older take-homes and common 60-90 minute online assessments"
time_box: "about 3 hours in the recent report; assessments 60 to 90 minutes"
last_reviewed: 2026-12-13
---

# Cisco take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/cisco](https://thita.ai/take-home-assignments/cisco?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small service that ingests device status events and answers questions about fleet health. Events look like `{"device": "sw-12", "ts": 1700000000, "status": "up"}`. Implement an in-memory store with an HTTP or function interface (your choice) that reports current status per device, flapping devices (more than N status changes in a window) and total downtime per device.

### Requirements

1. Late and duplicate events are handled; the later timestamp wins for current status.
2. Flapping uses a sliding window and a configurable threshold.
3. A one-command way to run the tests and the service.
4. If you use an AI assistant, a `NOTES.md` section marking which parts it wrote and how you verified them.

### Stretch goals

- Persist to a file and recover after restart.
- A short script that replays a synthetic event stream and prints a summary.
- A review-ready explanation of every function, as if you were asked to walk through it live.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Time windows and late events behave exactly as specified |
| Operability | One command runs it; clear errors |
| Understanding | You can explain every line, including generated ones |
| Tests | Behaviour tests rather than line coverage |

### Time box

Three hours, then rehearse a one-hour walk-through.

### How to submit to yourself

Run your tests with one command, then record a five-minute explanation of the code without notes and listen for the parts you hesitate over.

## How to stand out

1. If AI tools are part of the exercise, be able to explain every line they produced.
2. Make the project start with a single documented command.
3. Test behaviour, especially around time windows and ordering.
4. Prepare for a live change request during the review.
5. Keep a short list of limits and next steps.
6. For the assessment path, drill easy-to-medium array and string problems for 60 to 90 minutes.
7. Confirm the format with the recruiter; reports vary by location and year.

## What candidates report

Cisco's reports are a patchwork across years, countries and teams. The most striking recent one is a roughly three-hour take-home in which candidates build a full-stack app with AI agents and then explain it. Older reports describe a deployable-by-one-command take-home and a three-problem HackerRank. The most common format is an online assessment. Confidence is low: the strongest source is one July 2026 review seen only as a search snippet, it covers one role and location, and the other reports are from 2017 to 2025 and from other offices. Everything below is single-source.

| | |
|---|---|
| Roles | Software engineer, across several locations |
| Stack | Not stated; the recent report involves a full-stack web app built with AI agents |
| Time box | About 3 hours (a July 2026 Glassdoor review, snippet only); online assessments of 60 to 90 minutes |
| Deliverable | A working app plus a 1-hour review in the recent report; a fully tested, one-command deployable project in a 2017 report |
| How it is graded | Not stated; the recent report says you must explain what was generated |

The July 2026 snippet describes a recruiter call, the take-home, a one-hour review and a call with the CTO. A Bengaluru report from October 2025 describes building an AI-assisted web app, demoing it and making live changes, then computer science fundamentals. A Stockholm report from March 2026 mentions an "AI awareness" round and two medium-difficulty algorithm rounds. Older: a 2017 San Jose take-home that had to be tested and deployable with a one-line command, then a resume panel; a February 2024 Toronto HackerRank of three easy string and array problems.

### Sources

- [Glassdoor interview reviews for Cisco (listing)](https://www.glassdoor.com/Interview/Cisco-Interview-Questions-E1425.htm), read 2026-12-13 (the listing blocked automated reads, HTTP 403, so we only saw review snippets through search): reviews from July 2026 (AI-agent full-stack take-home of about 3 hours, a 1-hour review, a call with the CTO), October 2025 (Bengaluru), March 2026 (Stockholm) and 2017 (San Jose). We could not confirm the exact review pages, so no review-specific link is given.

Also seen via search and not opened: a Jointaro entry for a Cisco software engineer in Toronto, February 2024 (HackerRank take-home of three easy problems); the page returned HTTP 429 when we tried to read it.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/cisco-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Samsung
slug: samsung
reported_format: "Depends on the organisation. Samsung R&D Institute India (Bangalore, Noida): online coding assessments, then technical and HR interviews. Samsung Research America: one 2018 report of a four-day take-home web project, other reports of live coding"
time_box: "SRI India: coding rounds of about 90 minutes to 3 hours; SRA: a four-day window (2018 report)"
last_reviewed: 2026-12-13
---

# Samsung take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/samsung](https://thita.ai/take-home-assignments/samsung?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A home has devices with named states (for example a light with `on` or `off`). Rules say: when this event occurs and these conditions hold, set these device states.

### Requirements

1. Devices and events are plain data; `emit(event)` evaluates rules in priority order.
2. A rule has an event name, conditions on device states and actions that set states.
3. An action that changes state may trigger further events (`state_changed`), processed in order.
4. Prevent infinite loops: stop after a maximum chain depth and report which rules fired.
5. Return a log of every rule that fired and every state change.
6. Tests: a chain of two rules, conflicting rules by priority, a loop that must be cut, an unknown device.

### Stretch goals

- Time-based conditions with an injected clock.
- Load rules from a small text format and report syntax errors with line numbers.
- A dry-run mode that reports what would change.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Ordering, chaining, loop cutting |
| Design | Data-driven rules, small evaluator |
| Tests | Loops and conflicts covered |
| Notes | Limits and complexity |

### Time box

Two hours for the core; for SRI-style timed practice, also do three smaller algorithm problems in ninety minutes.

### How to submit to yourself

Run the tests, then explain the loop guard aloud as you would in an interview.

## How to stand out

1. Identify your organisation first; the loop for SRI campus roles and for SRA is not the same.
2. For SRI, practise timed coding with several questions in about ninety minutes and one hard question in two hours, both reported.
3. Prepare DSA, OOP, databases, operating systems and networks for technical rounds, as listed in accounts.
4. Know every project on your resume; CV questioning is reported.
5. For an SRA take-home, build a small REST service and a client with tests and a README; the one report did exactly that in four days of calendar time.
6. Prepare for a live coding phone interview after any take-home.
7. Ask the recruiter for the stages in writing.

## What candidates report

Samsung hires software engineers through many organisations, and the reports are very different by organisation. This page keeps them apart: Samsung R&D Institute India (SRI) in Bangalore and Noida, and Samsung Research America (SRA). We found no report for Samsung Research in Korea or other units, so we say nothing about them.

| | |
|---|---|
| Organisations | SRI-Bangalore, SRI-Noida (mostly campus and early-career); SRA (Fullerton, Mountain View, New York) |
| Stack | Not stated for SRI; REST services plus a client-side app in the 2018 SRA report |
| Time box | SRI: a coding round of about 90 minutes with three questions, 2 to 3 hours with one or more; SRA: four days |
| Deliverable | SRI: solutions in an online coding test; SRA: a take-home project |
| How it is graded | SRI: test cases, then technical interviews on DSA, OOP and your resume; SRA: not stated |

**What recurs at SRI.** An online coding assessment, then technical face-to-face rounds, then HR. Bangalore campus accounts list four rounds, or three online assessments plus a technical and an HR interview. Technical rounds cover data structures, OOP, databases, operating systems, networks and the projects on your CV.

**What is a single report.** The SRA four-day take-home (June 2018, Fullerton) involving REST services and a client application, followed by a technical phone interview with live coding; a Noida candidate in late 2025 with a two-hour round of one question; a 2024 Bangalore candidate who felt heavily questioned on the CV.

**What we could not find.** The content of the SRA take-home, any recent SRA take-home report, or any SRI take-home.

### Sources

- [GeeksforGeeks: Samsung R&D interview experience, Bangalore, on-campus, 2022](https://www.geeksforgeeks.org/samsung-rd-interview-experience-bangalore-on-campus-2022/), interview January 2022, page last updated 23 July 2025, read 2026-12-13 (page opened): SRI-Bangalore campus, Co-Cubes online test of three problems in 90 minutes, two technical rounds, HR; campus intern-plus-full-time hire
- [Glassdoor interview reviews for Samsung R&D Institute India, Bangalore](https://www.glassdoor.co.in/Interview/Samsung-R-and-D-Institute-India-Bangalore-Interview-E520007.htm), seen via search, read 2026-12-13 (page not opened, review-specific ID dropped, dates not visible): Bangalore loops
- [Glassdoor interview reviews for Samsung R&D Institute India, Noida](https://www.glassdoor.com/Interview/Samsung-R-and-D-Institute-India-Noida-Interview-E520008.htm), seen via search, read 2026-12-13 (late 2025 per search result; page not opened, review-specific ID dropped): a two-hour single-question round
- [Naukri Code360: Samsung R&D Institute interview experience, Jan 2022](https://www.naukri.com/code360/interview-experiences/samsung-r-d-institute/samsung-r-d-institute-interview-experience-jan-2022-exp-0-2-years), January 2022 per its title, read 2026-12-13 (search summary only, not opened): SRI campus process
- [Glassdoor interview reviews for Samsung Research America](https://www.glassdoor.com/Interview/Samsung-Research-America-Interview-E295294.htm), seen via search, read 2026-12-13 (the take-home review is dated June 2018; page not opened, review-specific ID dropped; most SRA reviews in the results are 2014 to 2018 and some are internship or research roles): four-day take-home

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/samsung-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

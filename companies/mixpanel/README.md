---
company: Mixpanel
slug: mixpanel
reported_format: "Take-homes reported mainly for support roles (a customer email task); a July 2026 report describes a take-home and a presentation to a three-person panel, but for a non-engineering loop"
time_box: "30 minutes for the support-role task in one report; unknown for engineers; one 2026 reviewer says the assessment took many hours"
last_reviewed: 2026-12-13
---

# Mixpanel take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/mixpanel](https://thita.ai/take-home-assignments/mixpanel?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an event analytics core. Events have a user id, name, timestamp and properties. Implement a funnel (users who did step A, then B, then C within a time window), and a daily active users count, over an in-memory event list.

### Requirements

1. Funnel steps must occur in order, each within the window from the previous step.
2. A user counts once per funnel, even with repeated steps.
3. Daily actives are by UTC day with a documented definition of 'active'.
4. Tests with hand-checked small datasets and `NOTES.md` on scaling to billions of events.

### Stretch goals

- Retention table: of users who joined on day 0, how many returned on day N.
- Property filters on steps.
- An approximate distinct count with a documented error bound, compared with the exact one.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Funnel ordering and window rules match hand-computed answers |
| Design | Query logic separated from storage |
| Tests | Out-of-order events, repeated steps, window edges |
| Communication | Notes explain results in plain words |

### Time box

Four hours, then a five-minute presentation of results.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Define 'a user did step B after A within a window' precisely, then test it.
2. Hand-compute the answer for a tiny dataset and use it as a test.
3. Prepare a short presentation; Glassdoor lists one for software development engineers and one 2026 non-engineering loop ends with a panel.
4. Explain what an analytics number means in plain words, a skill support roles also test.
5. For support roles, practise a clear email reply: restate the question, give steps, say how to verify.
6. Plan for slow follow-up; reviewers report 2-3 weeks of silence.
7. Know how event data is stored and why queries scan columns, for design discussion.

## What candidates report

For Mixpanel, the take-homes we found are for support engineers and one 2026 non-engineering loop. Glassdoor lists a presentation as a stage for software development engineer interviews, but that page rests on two interviews. The sample is small.

| | |
|---|---|
| Roles | Support engineer (most reports); a July 2026 take-home plus panel report is for a non-engineering role; software development engineer data is two interviews |
| Stack | Unknown |
| Time box | 30 minutes for a support-role task |
| Deliverable | A written reply to a sample customer email; for an engineer, work then a final presentation |
| How it is graded | Unknown; reviewers complain of 2-3 weeks of silence after submitting |

Support-role candidates describe a first-phase online task answering a customer email, sometimes timed at 30 minutes before
speaking to anyone, followed by a three-part interview of about two and a half hours. One reviewer says a rejection came with
little explanation. A July 2026 Glassdoor review lists a recruiter screen, hiring manager, L&D leader, legal leader and
stakeholder interviews, a take-home assessment and a final presentation to a three-person panel; the stages point to a
non-engineering role, so do not read it as a software engineer loop. Another July 2026 review says the assessment and panel
prep took many hours. Glassdoor's software development engineer page (updated April 2026, two interviews) lists a presentation
as a stage in both. One reviewer complains of 2-3 weeks of silence after submitting a take-home.

### Sources

- [Glassdoor interview listing for Mixpanel, Glassdoor](https://www.glassdoor.com/Interview/Mixpanel-Interview-Questions-E406910.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): take-home and three-person panel presentation in a non-engineering loop, and many hours of effort (July 2026); presentation listed as a stage (software development engineer; updated April 2026; two interviews); customer email take-home (support engineer; undated); timed take-home before any conversation and weeks of silence

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/mixpanel-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

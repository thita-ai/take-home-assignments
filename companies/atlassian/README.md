---
company: Atlassian
slug: atlassian
reported_format: "Official process lists coding, systems design, manager and values interviews; a 2 to 3 hour take-home appears only in an unverified third-party claim"
time_box: "unknown; official coding interview length not stated in what we read"
last_reviewed: 2026-12-13
---

# Atlassian take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/atlassian](https://thita.ai/take-home-assignments/atlassian?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Design and implement an issue tracker core in Python: issues with a key, title, status and assignee; a workflow that defines which status transitions are allowed; and a query function over issues (by status, assignee, or text). The point is the design, not the features.

### Requirements

1. Workflows are data; adding a status or transition needs no code change.
2. Illegal transitions raise a specific error and leave the issue unchanged.
3. Queries can be combined, and the way you compose them is easy to extend.
4. `NOTES.md`: the classes you chose and the alternatives you rejected.

### Stretch goals

- Per-project workflows.
- An audit trail of every change with who and when.
- Watchers notified on a transition, using an observer you can test without sleeping.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Design | Clear responsibilities, small interfaces, easy extension |
| Correctness | Transition rules enforced everywhere |
| Tests | Behaviour tests rather than mirroring the implementation |
| Communication | Alternatives and trade-offs written down |

### Time box

Two hours is our own figure for a task this size. Atlassian's pages do not state the length of the coding interview or of any take-home.

### How to submit to yourself

Run your tests and then explain the design aloud in five minutes; note where you needed to say "it depends".

## How to stand out

1. Treat reasoning as the deliverable; narrate decisions.
2. Pick a language you are fluent in; the official page says any is fine.
3. Keep data structures and code design as separate preparation tracks.
4. Prepare real stories for the values interview, with a specific situation each.
5. For systems design, practise a 60-minute shape: requirements, estimates, design, trade-offs.
6. Know the product area you are applying to; the interviewers work on it.
7. If you do receive a take-home, treat it as a code-design exercise with a README.

## What candidates report

Atlassian publishes its engineering interview stages, and a take-home is not among them. One third-party guide (DesignGurus, undated) claims a two-to-three-hour take-home with a 24 to 48 hour window and a live walkthrough, which no other source corroborates. The official page is the strongest source here, but it is undated (footer 2026) and only silent on take-homes.

| | |
|---|---|
| Roles | Engineering roles, with coding tailored to frontend, backend, full stack or SRE |
| Stack | Any language is fine for the coding interview, per the official page |
| Time box | Systems design is 60 minutes; the unverified guide claims a 24 to 48 hour window for a 2 to 3 hour take-home |
| Deliverable | Data-structures and code-design exercises in the official coding interview |
| How it is graded | The official page says reasoning matters more than language conventions; a hiring committee reviews the debrief |

Per the official page, the stages are a coding interview with two parts, data structures and code design; a 60-minute systems design interview; a manager interview; a values interview, usually with an interviewer from outside your team; then a debrief and Hiring Committee. Other candidates mention an online assessment first and a live coding session through a third-party platform.

### Sources

- [Engineering interviewing at Atlassian](https://www.atlassian.com/company/careers/resources/interviewing/engineering), read 2026-12-13, undated (footer copyright 2026): official stages, language policy, hiring committee; systems design is 60 minutes, other durations not given; no take-home mentioned
- [How to nail your engineering interview (Atlassian)](https://www.atlassian.com/de/company/careers/resources/interviewing/how-to-nail-your-engineering-interview), read 2026-12-13, undated (footer copyright 2026): coding interview is data structures plus code design, any language, "how you think" matters most; no take-home and no coding duration
- [What is the Atlassian interview process like? (DesignGurus)](https://www.designgurus.io/answers/detail/what-is-the-atlassian-interview-process-like-round-by-round), read 2026-12-13, undated (footer 2026): the unverified claim of a 2 to 3 hour take-home, 24 to 48 hour window, then a live walkthrough

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/atlassian-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

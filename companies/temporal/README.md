---
company: Temporal
slug: temporal
reported_format: "No take-home found; reports describe a recruiter call, a 60-minute technical screen, coding at medium level, concurrency and system design"
time_box: "about 60 minutes technical screen (live)"
last_reviewed: 2026-12-13
---

# Temporal take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/temporal](https://thita.ai/take-home-assignments/temporal?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a miniature workflow engine. A workflow is a list of steps; each step is a function that may fail. The engine runs steps in order, persists progress to a JSON file after each step, retries a failed step with a backoff policy, and, if the process is killed and restarted, resumes from the first incomplete step without repeating a completed one.

### Requirements

1. Progress is persisted atomically so a crash mid-write cannot corrupt the file.
2. Retries use an injectable clock and a bounded number of attempts.
3. Steps are identified by name; a completed step is never re-run on resume.
4. A test that simulates a crash by raising inside the engine between steps and then resuming.
5. `NOTES.md`: what guarantees you provide (at-most-once, at-least-once) and why.

### Stretch goals

- A timer step that sleeps durably: it survives a restart and waits only the remaining time.
- Parallel steps with a join.
- A signal mechanism: external input can unblock a waiting step.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Resume semantics are exact and tested |
| Reliability thinking | Atomic writes and retry limits |
| Concurrency | Clear reasoning about a step running twice |
| Communication | Guarantees stated plainly |

### Time box

Four hours. No Temporal take-home exists in the reports, so this is our choice for the practice task; the only reported time box is the roughly 60-minute live screen.

### How to submit to yourself

Kill the process mid-run with a signal and resume; the output should show no repeated completed step.

## How to stand out

1. State the delivery guarantee you give and which one is impossible to give cheaply.
2. Write to a temporary file and rename, so persistence is atomic.
3. Show a crash test rather than describing one.
4. Know concurrency basics well; the recruiter call reportedly probes them.
5. Read about why workflow engines replay history, and mention it carefully.
6. Prepare why you want to work on durable execution specifically.
7. Practise coding at medium level for the 60-minute screen.

## What candidates report

We found no public evidence of a take-home at Temporal (temporal.io, the durable workflow company). Reports describe a recruiter call, a technical screen of about 60 minutes, coding at a medium difficulty, a concurrency question and system design. The sources are a third-party guide we read and Glassdoor snippets. Confidence is low that no take-home exists.

| | |
|---|---|
| Roles | Software engineer, including senior open-source server roles |
| Stack | A third-party guide says Go for the server, with Java, TypeScript and Python SDKs; this is unverified against official docs |
| Time box | Technical screen about 60 minutes; whole process 2 to 5 weeks across reports |
| Deliverable | Live coding, a concurrency question and a system design |
| How it is graded | Unknown |

The techinterview.org guide (published May 2026, updated July 2026) describes a recruiter screen, a 60-minute coding interview, and a virtual onsite with two coding sessions, system design, a craft deep dive and a behavioural round, over 3 to 5 weeks; it does not mention a take-home. The recruiter call is said to probe distributed systems and concurrency fluency and why you want Temporal. Glassdoor reviews seen through search describe a process of about two weeks for a senior open-source server role (July 2025) and about four weeks in another review, and one full-loop review lists a medium system design, a medium coding interview and a difficult concurrency coding round. Two 1point3acres threads titled as Temporal technical phone screens exist; we could not see their content.

### Sources

- [Temporal interview guide 2026 (techinterview.org)](https://www.techinterview.org/companies/temporal-interview-guide/), published 2026-05-06, updated 2026-07-03, read 2026-12-13: stages, 3 to 5 week cycle, no take-home mentioned; its Go and storage claims are unsourced and we did not verify them against official docs
- [Glassdoor interview reviews for Temporal (WA), senior software engineer, open source server, seen via search, July 2025](https://www.glassdoor.ie/Interview/Temporal-WA-Senior-Software-Engineer-Open-Source-Server-Interview-Questions-EI_IE6755876.0,11_KO12,55.htm), read 2026-12-13 (search snippet only): a two-week process
- [Glassdoor interview reviews for Temporal, seen via search, December 2026](https://www.glassdoor.com/Interview/Temporal-Interview-Questions-E6089711.htm), read 2026-12-13 (search snippets only, review dates not confirmed): a staff phone screen on system design and concurrent programming; a full loop with a difficult concurrency coding round
- [Temporal full-time software engineer technical phone screen (1point3acres)](https://www.1point3acres.com/interview/thread/1172917), undated, read 2026-12-13 (search snippet only): a thread exists; its content was not seen

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/temporal-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

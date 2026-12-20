---
company: Duolingo
slug: duolingo
reported_format: "Official process has no take-home; some candidate snippets mention one with conflicting time and pay"
time_box: "official online coding task up to 60 minutes (new grad); take-home claims range from 4 hours to about a week"
last_reviewed: 2026-12-13
---

# Duolingo take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/duolingo](https://thita.ai/take-home-assignments/duolingo?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`SpacedReview` schedules vocabulary review. Each word has an interval in days; a correct answer doubles the interval, an incorrect one resets it to one day. Implement a scheduler with `answer(word, correct, today)` and `due(today)`, then review a provided buggy version of the same scheduler: write down at least four defects you find by reading it, before running anything.

### Requirements

1. The scheduler is deterministic and takes dates as arguments, never reading the clock.
2. `due(today)` returns words in order of how overdue they are.
3. A written code review of the buggy version: location, problem, severity and suggested fix for each issue.
4. `NOTES.md`: how you would test a learning schedule against real data.

### Stretch goals

- Cap the maximum interval and make it configurable.
- Fuzzy matching of typed answers with a small edit-distance allowance.
- An A/B-testing hook that assigns users to two interval policies deterministically.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Intervals and ordering behave as specified |
| Reading code | Review findings are specific, prioritised and correct |
| Testing | Deterministic tests with injected dates |
| Communication | Reviews are kind and actionable |

### Time box

Two hours: 75 minutes to build, 45 minutes to review, matching the lengths of the official rounds.

### How to submit to yourself

Write your own buggy version for a friend, swap, and compare findings.

## How to stand out

1. Practise reading code for defects, since the official process includes a code review round.
2. For the pair-programming round, narrate and ask questions of your partner.
3. Inject time; never call the clock in logic you want to test.
4. Prefer small functions that are easy to review.
5. Review the languages the official post names for your platform.
6. Do not rely on take-home claims; ask your recruiter what to expect.
7. If a payment is mentioned, ask for it in writing.

## What candidates report

Duolingo's own engineering post describes its process, and it does not mention a take-home. A few snippets and one forum post do, but they are undated or very old, they disagree on length and on whether it was paid, and one source contradicted its own snippet when we read it. Confidence is low. The official post is dated 20 August 2024, so it is current, but it only shows what is published, not what every team sends.

| | |
|---|---|
| Roles | Software engineer; the online task is for new grad and university hiring |
| Stack | Kotlin for Android and Python, Java and Swift for iOS appear in the official code-review round |
| Time box | Official: online task up to 60 minutes, live algorithm interview 60 minutes, pair programming 75 minutes, code review 60 minutes. Unofficial take-home claims: 4 hours, about 8 hours, one week |
| Deliverable | Official: live coding, a pair-programmed task on a production-like codebase, a code review exercise |
| How it is graded | The official post describes what each round assesses; take-home grading is unknown |

The official post lists a recruiter conversation, an online coding task for new grads (auto-graded), a 60-minute algorithm interview in CodeSignal, 75 minutes of pair programming on a production-like codebase, a 60-minute code review in CodeSignal, a whiteboard for new grads and a 60-minute design interview for industry roles. A snippet says a take-home was paid at 500 dollars; a Blind snippet says about 8 hours and the same payment; another source says one week in 2014. A FinalRound AI page, when fetched, described a 90-minute three-problem assessment that it also calls "take-home style", not a project, so we treat its snippet as unreliable.

### Sources

- [Interviewing with Duolingo's engineering team](https://blog.duolingo.com/interviewing-with-duolingos-engineering-team), read 2026-12-13, published 2024-08-20: official stages and durations; no take-home
- [Duolingo SWE interview guide 2026 (PrachHub)](https://prachub.com/interview-guide/duolingo-software-engineer-interview-questions-guide-2026), read 2026-12-13, published 2026-09-22 (updated 2026-09-24): candidate-reported rounds, no take-home
- [Duolingo interview process (FinalRound AI)](https://www.finalroundai.com/blog/duolingo-interview-process), read 2026-12-13, undated (cites compensation data as of September 2026): describes a 90-minute, three-problem online assessment, contradicting its own search snippet

Also seen via search and not opened, so no links: a Glassdoor question titled "Take-home project" for Duolingo (undated; a paid take-home mention), a Blind post (undated; about 8 hours and a payment claim), and a Jointaro entry (2014; one week).

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/duolingo-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

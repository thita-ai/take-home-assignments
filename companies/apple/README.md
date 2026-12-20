---
company: Apple
slug: apple
reported_format: "Team-dependent: some hiring managers send a take-home (a 24-hour Python exercise in one report, a scaled-down internal tool in another), usually followed by a walkthrough; many loops have none"
time_box: "Two reports: 24 hours to return a Python exercise; about a week for a scaled-down internal tool"
last_reviewed: 2026-12-13
---

# Apple take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/apple](https://thita.ai/take-home-assignments/apple?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/regroup.py` reads a plain-text release-notes file where each line is `[component] severity: message`, and prints it grouped
by component, ordered by severity. Make it robust, document it and prepare to walk a stranger through it.

### Requirements

1. Keep the baseline output format and the error that names the bad line number.
2. Add a command-line entry point that reads a file path and prints the result; handle a missing file with a clear message.
3. Write `NOTES.md` as if recording a walkthrough: the approach, three decisions, one thing you would change with a week.

### Stretch goals

- Add a `critical` severity that sorts first.
- Collapse identical messages within a component and show a count.
- Make component sorting case-insensitive.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Stable ordering, clean errors, no crash on blank lines or comments |
| Design | Parsing separate from formatting; small functions you can explain |
| Tests | Table-driven cases, a malformed-input case, one large-input case |
| Communication | You can explain every line aloud in a few minutes |

### Time box

Four hours. Apple's real time box is unknown, so this is our own choice, not a reported figure. Spend the last 30 minutes rehearsing your explanation.

### How to submit to yourself

```
cd companies/apple/starter
make test
STRETCH=1 make test
```

Then explain your solution out loud to a friend or a recording, uninterrupted, for ten minutes.

## How to stand out

1. Assume the code is the start of a conversation. Be ready to defend each choice and to name a rejected alternative.
2. Ask the recruiter whether the exercise is timed, which language is expected and whether you will walk through it live.
3. Match the style of the language you chose: type hints, docstrings and small functions in Python.
4. Test failure paths (bad input, empty file) before the happy path polish.
5. Keep dependencies at zero unless the instructions allow them. A reviewer should run it in one command.
6. Write the README for a reader who has never seen the task. One interviewer describes a take-home that mirrors the team's real tooling, so show you can deliver something shippable.
7. Respect the stated deadline whatever it is; a 24-hour window is not an invitation to use all of it.

## What candidates report

Apple has no single take-home. Interview prep guides say the hiring manager decides whether a candidate gets one, so some
candidates see it and many do not. Everything below is anecdote from guides and reviews.

| | |
|---|---|
| Roles | Software engineers on various teams; format depends on the team |
| Stack | One report: Python. Another: an internal tool built with the team's real technologies |
| Time box | 24 hours to return a Python exercise (one candidate account, undated, about a year old); about a week for a scaled-down internal tool (one interviewer's description, undated) |
| Deliverable | Working code, then a live walkthrough of your solution and decisions, sometimes as a pair-programming session |
| How it is graded | Unknown. Reports stress explaining choices in the follow-up |

**What recurs.** A take-home, when present, sits near the phone screen stage, and success leads to a conversation where you walk
through what you built. Prep guides also describe loops with recruiter calls, one or two technical screens and a virtual onsite, with
no take-home at all. Time to hire is reported as one to four months.

**What is a single report.** The 24-hour open-ended Python task followed by a 45-minute screen (half walkthrough, half palindrome-style question) and the week-long internal tool are each one account.

### Sources

- [aced.io: Apple company page](https://www.aced.io/companies/apple), read 2026-12-13, page marked "Updated Dec 2026": says "some teams add a 24-hour Python take-home before the screen"; nothing more on the take-home
- [aced.io: Apple software engineer interview experience](https://www.aced.io/experiences/apple-software-engineer-interview-c85e6b), read 2026-12-13, no absolute date (interview roughly eight months before capture): open-ended Python take-home for a system-style problem within 24 hours, then a 45-minute screen walking through it plus a palindrome-style question
- [interviewing.io: Apple interview questions](https://interviewing.io/apple-interview-questions), read 2026-12-13, undated: some teams give take-homes around the phone screen, the hiring manager decides; one interviewer describes a week-long scaled-down internal tool, then live debugging and architecture onsite

None of these is an Apple source: we found and read no Apple page describing a take-home. The earlier Exponent URLs now redirect to aced.io.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/apple-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

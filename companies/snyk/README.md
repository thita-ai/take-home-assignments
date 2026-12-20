---
company: Snyk
slug: snyk
reported_format: "Anonymous reviews and a third-party guide describe a take-home built around reviewing a pull request (one report: dependency trees), discussed live with two engineers who then implement a related change; older reports describe a package-manager-style API task"
time_box: "No time box found; the guide says candidates complete it on their own schedule"
last_reviewed: 2026-12-13
---

# Snyk take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/snyk](https://thita.ai/take-home-assignments/snyk?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Part A. Build a feature-flag evaluator. A flag has an ordered list of targeting rules, an optional percentage rollout and a list of prerequisite flags that must evaluate to on first. Given a flag set and a user (id, country, plan), return each flag's value and the reason (which rule, which rollout bucket or which failed prerequisite).

Part B. Write a second, deliberately flawed implementation with five planted problems (for example a rollout bucket computed with a hash that changes between runs, a rule list evaluated in the wrong order, prerequisite flags that loop forever on a cycle). Then review it as pull-request comments ordered by severity.

### Requirements

1. Rules match on attributes with `equals`, `in` and numeric comparison operators; the first matching rule wins.
2. Rollouts are deterministic: the same user and flag always land in the same bucket, and raising the percentage never moves an already-included user out.
3. Prerequisites form a graph: handle diamonds (two flags sharing a prerequisite) and report a cycle as an error instead of looping.
4. Output is sorted by flag key, each with its reason.
5. Unknown flags, attributes or malformed rules produce a clear error.
6. Part B: at least five review comments, each with severity, evidence (a failing input) and a suggested fix.

### Stretch goals

- Report which flags would change if a rollout percentage went from 20 to 40.
- Mark flags whose prerequisites are permanently off.
- A command-line wrapper reading JSON.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Rule order, stable rollout buckets, cycles and diamonds handled |
| Review quality | Specific, kind, prioritised comments with a failing input each |
| Tests | A test for each planted problem |
| Communication | Notes read well without you in the room |
| Judgement | Distinguishes a bug from a nit |

### Time box

Four hours: two for Part A, one for Part B, one to tidy (our own box; no time limit is reported for the real take-home).

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Practise reviewing real pull requests in an open-source project for an hour at a time.
2. Order comments by severity and lead with correctness and security issues, not style.
3. Make every comment actionable: what you saw, why it matters, what you suggest. Keep the tone kind; the guide says kindness is graded.
4. Reproduce suspected bugs with a tiny input before claiming them.
5. In the live follow-up, think aloud. The guide says silent coding reads as a weakness.
6. Know how stable hashing and percentage rollouts behave, since the review will probe correctness under change.
7. Prepare two stories for the values round with concrete outcomes.

## What candidates report

Snyk's reported take-home is unusual: you review code instead of writing a system from scratch. Several recent reviews and a third-party guide agree on that, mostly for senior roles in London, though none is an official Snyk description. The practice task combines a small dependency-risk tool with a review of a planted flawed pull request.

| | |
|---|---|
| Roles | Mostly senior software engineers, per the reviews we saw |
| Stack | Not stated; one report ties the pull request to dependency trees, which fits Snyk's product |
| Time box | Not stated; guide says you complete it on your own schedule |
| Deliverable | Written review comments on a pull request |
| How it is graded | Per the guide: judgement about the code and the clarity and kindness of the comments |

A recent review lists a screening call, a pull-request review exercise followed by a call with a couple of developers to discuss the results, and a timed coding exercise with one other developer. The third-party guide describes the follow-up as two engineers discussing your comments first, then implementing a related change with you live. It also lists a design discussion for senior roles, near Snyk's scanning and dependency work, and a values interview built on four values. Older reviews, from around 2020, describe a different take-home: an API endpoint resembling a package manager. Because formats changed, prefer recent reports, and ask which you will get.

### Sources

- [What Is the Snyk Interview Process Like?, DesignGurus](https://www.designgurus.io/answers/detail/what-is-the-snyk-interview-process-like-round-by-round), undated, read 2026-12-13: rounds, pull-request review take-home, pair follow-up, values (third-party)
- [Glassdoor interview listing for Snyk, Glassdoor](https://www.glassdoor.com/Interview/Snyk-Interview-Questions-E2094989.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): take-home pull-request review related to dependency trees; older report of a package-manager-style API task
- [Snyk senior software engineer experiences, Jointaro](https://www.jointaro.com/interviews/companies/snyk/experiences/role/senior-software-engineer/), undated, seen via search 2026-12-13 (snippet only): senior candidate experiences

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/snyk-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

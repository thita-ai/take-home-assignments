---
company: LangChain
slug: langchain
reported_format: "Take-home inside a real codebase (a day on site or a week remote), a benchmark-optimisation task (one-week window), or for deployed engineers a product presentation and an agent build; then a review, extension or presentation"
time_box: "a day on site or a week remote (Aced guide); one week with a written report and 30-minute code review (June 2026 candidate); 4-6 hours (third-party guide); no limit stated for deployed engineers"
last_reviewed: 2026-12-13
---

# LangChain take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/langchain](https://thita.ai/take-home-assignments/langchain?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a small library that takes a list of scenarios (an input and an expected output), runs two implementations of the same
function (a baseline and a candidate, for example two text-normalisers or two tokenisers), and reports which scenarios
each passes, which ones regressed, which ones were fixed, and how long each took. You write the functions and scenarios.

### Requirements

1. Scenarios are data (a list or a JSON file), not hard-coded tests.
2. The report distinguishes fixed, regressed, still failing and still passing, and prints or saves as JSON.
3. An exception inside either function is a recorded failure, not a crash.
4. Timing is measured with an injectable clock so your own tests are deterministic.
5. Tests for each rule, and `NOTES.md` on how you would choose scenarios and when a pass summary can mislead.

### Stretch goals

- Repeat each scenario N times and flag flaky results.
- A tolerance or custom comparator per scenario.
- A one-line verdict ("ship / do not ship") with the rule you used, and a note on why one number is not enough.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Every scenario lands in exactly one of the four buckets |
| Design | Scenarios, runners and reporting are separate |
| Tests | No sleeping, no network, errors covered |
| Judgment | Notes address coverage of scenarios, flakiness and regressions hidden by an average |

### Time box

Five hours, which sits between the 4 to 6 hours a guide reports and the day-long format. Keep the report readable; a
reviewer will ask which decision you changed most.

### How to submit to yourself

No starter is provided for this company. Make a `solution/` folder with `tests/` and run `python3 -m unittest discover -s tests -v`.

## How to stand out

## How to stand out

1. Read unfamiliar code before changing it; leave a short map of what you learned.
2. Add evaluation, not only features. Any change you cannot measure is hard to trust.
3. Make the report readable; reviewers debug your reasoning from it.
4. Be ready to explain the decision you changed most and how you judged it right.
5. For deployed roles, practise presenting to a non-technical audience.
6. Check the AI-tools policy in your invitation; one guide says all tools were allowed in a recent loop.
7. Budget the time you were given; keep the notes short and honest.

## What candidates report

LangChain is reported to lean on practical, open-book take-homes for senior and deployed-engineer roles. Sources are
third-party guides and candidate write-ups from 2026, all readable but none from LangChain. They disagree on the time box
(a few hours, a day, a week) and on the task, and some candidates report no take-home, so treat each as one report.

| | |
|---|---|
| Roles | Software engineer, senior and staff engineer, deployed (forward-deployed) engineer |
| Stack | A multi-part feature on LangChain's real codebase (Aced guide); a benchmark with POST and GET endpoints using S3 as the store (June 2026 senior candidate); for deployed engineers, a product presentation and a demo agent built with LangGraph Studio |
| Time box | A day on site or a week remote (Aced guide); one week (June 2026 candidate); 4-6 hours (third-party guide); no limit stated for deployed engineers |
| Deliverable | Code, a written report with data analysis, then a review, extension task or technical presentation |
| How it is graded | The June 2026 senior candidate was asked in a 30-minute code review which decision they changed most, how they judged it right, and how they would redesign it |

The Aced software engineer guide (formerly Exponent; undated, a 2026 page) says one recent loop used an older branch of the
repo, allowed any tools including AI, and had a Slack channel with engineers for requirement questions only. The June 2026
candidate's task was to speed up a benchmark whose POST took about 20 seconds against a target of about 5 to 7 seconds. The
Aced deployed-engineer guide describes two take-homes (presenting a LangChain product to a non-technical audience, and
building a customer-support demo agent from provided data) with no stated time limit, and a process that often takes about
a month. The techinterview.org guide (published 24 April 2026) says 4 to 6 hours on an LLM-application engineering
problem for some senior and staff roles; it does not describe the format in more detail.

### Sources

- [Aced (formerly Exponent): LangChain software engineer interview guide](https://www.aced.io/guides/langchain-software-engineer-interview), read 2026-12-13 (page loaded; no publication date shown, 2026 page): multi-part feature on the codebase, a day on site or a week remote, tools including AI allowed in one loop
- [Aced (formerly Exponent): LangChain deployed engineer interview guide](https://www.aced.io/guides/langchain-deployed-engineer-interview), read 2026-12-13 (page loaded; no publication date shown, 2026 page): product presentation and agent-build take-homes, no time limit stated
- [PracHub: LangChain Senior+ software engineer, take-home optimisation then onsite](https://prachub.com/interview-experiences/langchain-seniorplus-software-engineer-interview-experience-take-home-optimization-then-three-onsite-rounds-in-one-day), read 2026-12-13 (page loaded; posted 2026-08-25, interview June 2026): benchmark optimisation, one week, written report, 30-minute code review
- [techinterview.org: LangChain interview guide 2026](https://www.techinterview.org/companies/langchain/), read 2026-12-13 (page loaded; published 2026-04-24, updated 2026-07-12; third-party): 4-6 hour take-home for some senior and staff roles

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/langchain-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

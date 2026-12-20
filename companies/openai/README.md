---
company: OpenAI
slug: openai
reported_format: "Take-home then a review call in some loops (forward deployed, data science, growth); many engineering loops go to live coding"
time_box: "not stated by OpenAI; about 5 hours in one guide we could not read; often none"
last_reviewed: 2026-12-13
---

# OpenAI take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/openai](https://thita.ai/take-home-assignments/openai?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/meter.py` records usage events (`{"id", "customer", "units", "ts"}`, with `ts` in whole seconds) and totals them per customer per day. Customers may have a daily limit. Events come from several services, so the same event can arrive twice and an event can arrive after later ones. The baseline sums units and never warns anyone. Make it correct for that stream. Time is always passed in, so there is no clock and no network.

### Requirements

1. Keep every baseline test green.
2. An event id seen before is ignored, so its units count once. The same id with different content raises `ValueError` and changes nothing.
3. `record` returns the alerts the event caused, each `{"customer", "day", "threshold"}`. A customer with a limit gets an alert at 80 and at 100 percent of it (reached means at or above, in integer arithmetic), lowest first, each at most once per customer per day. Customers without a limit never alert.
4. A late event counts for the day of its own `ts` and can raise that day's alerts.
5. `report(day)` returns one row per customer, sorted by customer: `{"customer", "used", "limit", "percent"}` with `percent` rounded down. Customers with a limit but no usage appear with zero; customers without a limit have `limit` and `percent` set to `None`.
6. Write `NOTES.md`: what you chose to treat as a duplicate and why, and what changes at ten thousand events per second.

### Stretch goals

- `used_window(customer, now)` totals the trailing 24 hours instead of a calendar day.
- A per-customer day boundary: `Meter(limits, tz_offsets={"c": 19800})` shifts that customer's days.
- Describe, in prose only, how you would keep the alerts exactly-once if the meter ran on two machines.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Duplicates, late events and the exact 80 and 100 boundaries handled; alerts neither lost nor repeated |
| Design | Small functions; no clock or I/O inside the meter; one obvious place that decides what an alert is |
| Tests | You add cases for a limit of 1, an event exactly on a day boundary and a duplicate that arrives after its alert; the given tests stay green |
| Communication | NOTES.md names trade-offs honestly and admits what is not production-ready |

### Time box

Five hours at most; stop earlier if the stretch goals tempt you past the box.

### How to check yourself

```
cd companies/openai/starter
make test                 # baseline only; the requirement and stretch tests are skipped
make check                # compiles the code and runs the baseline; passes on the starter
make requirements         # the core requirement tests; fails until you build them
STRETCH=1 make test       # everything, including the stretch tests
```

Requirements 2 to 5 are the `Requirements` tests (run by `make requirements`), and the first two stretch goals are the `Stretch` tests.

## How to stand out

1. Write down, before coding, what makes two events "the same" and what you do when only the units differ. Reviewers in a walkthrough ask about edges.
2. Keep time out of the meter. If your code reads the clock or sleeps, your tests become slow and flaky.
3. Add a test where the duplicate arrives after the alert it caused, not only before.
4. If the invitation mentions OpenAI APIs, read their docs first and note which behaviour (rate limits, retries) you relied on.
5. Prepare to defend one decision in the walkthrough; pick the one you are least sure about and say so.
6. Keep the README short: how to run, what is done, what is not.
7. Ask the recruiter about the policy on AI assistants before you start.

## What candidates report

Reports about an OpenAI take-home disagree and none is from OpenAI. Some candidates describe a take-home you later present, others go straight to live coding. We tell you where each claim comes from.

| | |
|---|---|
| Roles | Forward deployed, data science and growth loops are described as take-home plus review; software engineering is team dependent |
| Stack | Unknown; one guide (unread) says you may be asked to build on OpenAI's APIs |
| Time box | Not stated by OpenAI. About 5 hours in one guide we could not open; no time limit on the aced.io page |
| Deliverable | A build or business case, then a virtual review conversation |
| How it is graded | aced.io says the review tests why you chose each path and how you would adapt it to a new customer need; no rubric is published |

**What recurs.** aced.io (updated Dec 2026) says "take-home, then a virtual review in most loops", with the task a build or business case, "such as the forward deployed take-home". The review asks why you chose each path and how you would adapt it. A candidate quote on that page: "the take home was basically the job."

**What is thin.** The five-hour figure and the "build on OpenAI's APIs" detail come from a search snippet of an IGotAnOffer guide that returned an error when we opened it (2026-12-13), so we treat it as second-hand. One unverified report describes a webhook delivery task; we could not trace it to a readable source, so we do not rely on it. We found no OpenAI page that describes a software engineering take-home.

### Sources

- [OpenAI interview questions, process and experiences (aced.io, formerly Exponent's OpenAI page)](https://www.aced.io/companies/openai), read 2026-12-13, page marked "Updated Dec 2026": take-home then virtual review for forward deployed, data science and growth loops; no time limit stated
- [OpenAI software engineer interview (IGotAnOffer)](https://igotanoffer.com/en/advice/openai-software-engineer-interview), undated; the page returned 403 on 2026-12-13, so the five-hour and OpenAI-API claims are from a search snippet only

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/openai-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

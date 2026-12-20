---
company: Substack
slug: substack
reported_format: "Substantial take-home after a recruiter and hiring-manager conversation, sometimes followed by a technical panel; format varies by role"
time_box: "unknown; candidates call it substantial"
last_reviewed: 2026-12-13
---

# Substack take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/substack](https://thita.ai/take-home-assignments/substack?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the core of a newsletter subscription service. Writers publish posts; readers subscribe to publications as free or paid; delivery decides who receives which post. Use any language, about four hours, and show your tests.

### Requirements

1. `subscribe(reader, publication, tier)` with tiers free and paid; upgrading and cancelling are supported; cancellation keeps paid access until the period end using an injected clock.
2. `publish(publication, post, audience)` where audience is `all` or `paid`, returning the list of recipients and a delivery record per recipient.
3. Delivery is idempotent: publishing the same post id twice does not email anyone twice.
4. A text search `search(publication, query)` that returns posts ranked by term frequency weighted by inverse document frequency, built by you without a library.
5. README with your data model, assumptions and the first thing you would change under a million subscribers.

### Stretch goals

- Add scheduled publishing with an injected clock.
- Add per-reader digest frequency (immediate, daily).
- Implement the TF-IDF ranking with an inverted index and show it beats rescanning.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Access rules, idempotent delivery, expiry boundary |
| Design | Delivery separated from the subscription model |
| Tests | Upgrade, cancel then publish, duplicate publish, ranking |
| Communication | Scope and assumptions stated up front, since reports mention vague scope |

### Time box

Four hours. Ask about scope before you start if you can.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- a paid reader who cancels still receives paid posts until the period end;
- publishing the same post id twice delivers once;
- an audience of paid excludes free readers;
- the ranking puts a post with a rarer matching term above one with a common term.

## How to stand out

1. Ask about scope, time expectations and what a good submission looks like before you start. One summary advises exactly that.
2. Write down your assumptions and design decisions as you go; reports suggest you will be asked to explain them.
3. Expect a walkthrough and prepare for it, even though one candidate says it was never scheduled.
4. Keep a time log and stop within a sensible budget. Candidates describe the project as demanding.
5. Cover correctness on subscription edge cases, not only the happy path.
6. Prepare for SQL and text-ranking questions; other Substack formats mention them.
7. Follow up politely if the process stalls, and keep your own record of dates.

## What candidates report

Interview summaries and Glassdoor reviews describe a Substack take-home that candidates call substantial and sometimes vague, with slow follow-up. Reports are few and mostly negative.

| | |
|---|---|
| Roles | Full stack and software engineer reviews |
| Stack | A frontend chart task and SQL-focused backend interviews are mentioned for other formats |
| Time box | Unknown; candidates describe a long turnaround and a demanding project |
| Deliverable | An implementation; one candidate was told a walkthrough would be scheduled |
| How it is graded | Not published |

**What recurs.** A summary of three reports describes a recruiter or HR screen, a hiring manager conversation, a take-home and sometimes a technical panel. All three ended without an offer and with limited feedback. One candidate said the assignment felt like real work for the company; another complained about disorganisation after investing significant time; another was told a walkthrough would follow and heard nothing for weeks.

**Other formats.** A frontend task to implement a chart, a SQL-focused backend interview and a first coding interview about document frequency and inverse document frequency for strings are reported for other Substack software roles.

### Sources

- [Substack software engineer interview guide (Interview Query)](https://www.interviewquery.com/guides/substack-software-engineer), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): summary of take-home reports
- [Glassdoor interview listing for Substack, Glassdoor](https://www.glassdoor.com/Interview/Substack-Interview-E3403284.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): candidate account of a process; another candidate review

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/substack-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

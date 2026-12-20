---
company: Block
slug: block
reported_format: "Role-dependent: a mobile take-home project published by Block itself (employee directory app, about 4-5 hours; page updated 23 Oct 2025), a take-home chosen instead of a live screen in some reports, a take-home followed by an extension interview, and live pairing or coding rounds"
time_box: "Official mobile project: about 4-5 hours of work, stop around 8 hours; other reports say about 2-4 hours"
last_reviewed: 2026-12-13
---

# Block take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/block](https://thita.ai/take-home-assignments/block?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory ledger for accounts holding whole cents. Support transfers between accounts, each carrying a client-supplied idempotency key.

### Requirements

1. `transfer(key, src, dst, cents)` moves money atomically; a repeated key with identical arguments returns the original result and changes nothing.
2. A repeated key with different arguments is an error naming the conflict.
3. Reject overdrafts and non-positive amounts; failed transfers leave balances unchanged.
4. `history(account)` returns entries newest first with a running balance.
5. `reverse(key)` creates a compensating transfer once; reversing twice is a no-op.
6. Tests for retry, conflict, overdraft, reversal of a reversed key, and a transfer to yourself.

### Stretch goals

- A daily send limit per account, with the day taken from an injected clock.
- A function proving the invariant that total money is constant across any sequence of calls.
- Return structured errors rather than strings.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Idempotency, atomicity, integer cents only |
| Structure | A small core, side effects at the edge, injectable clock |
| Tests | Retries and failures covered, not only the happy path |
| Notes | A README listing shortcuts and what you would do with more time |

### Time box

Three hours for the core; four to five with stretch goals and notes. Stop at the limit and write down what is missing.

### How to submit to yourself

Zip it as the official page asks: no build output, git history intact, private. Then fix any test that only passes on your machine.

## How to stand out

1. If it is the mobile project, treat the README as part of the grade: choices, shortcuts, trade-offs, next steps.
2. Write code as if headed to production, which is the stated standard; keep scope tight rather than adding screens.
3. Expect the take-home to become the agenda for a live session. Be ready to add a feature to your own code within an hour.
4. Be able to defend your architecture out loud: why that structure, what you would change.
5. Do not publish the project; the official page asks you to keep it private.
6. For Cash App-flavoured roles, show care with money: integer cents, idempotency, failure paths.
7. Ask the recruiter which format applies and how long it is meant to take, since reports differ.

## What candidates report

Block, Inc. is the parent company of Square, Cash App, TIDAL and TBD. This page covers the company-wide picture and Cash App; the Square seller-side engineering loop has its own page, [square](../square/README.md). Block publishes one assessment itself, a mobile project (its page shows "Updated 23 Oct 2025"), and anonymous reviews describe other formats. Confidence is medium, not high, because the official source covers mobile roles only.

| | |
|---|---|
| Roles | Mobile engineers (the official project), software engineers across Cash App and Square (reviews) |
| Stack | iOS or Android with native tooling for the official project; not stated elsewhere |
| Time box | About 4-5 hours, can be spread over a week, stop near 8 hours (official); about 2-4 hours or at most 2 hours (reviews) |
| Deliverable | A private zip or git repo with history, plus a README on choices and trade-offs (official) |
| How it is graded | Production-style code quality, structure and testability, completeness, behaviour and your strengths (official) |
| Follow-up | Two one-hour pairing sessions where you add features and explain your architecture (official) |

**What recurs.** A take-home that is extended live, rather than discarded. The official page says advancing candidates pair with two engineers to add features. A review describes an "extension interview" after the take-home, followed by a coding challenge and system design, over about three months.

**What is a single report.** One recruiter offering a choice between a take-home of 2-4 hours and a phone screen; a Cash App loop of five rounds including a take-home and a technical discussion; a take-home option such as reviewing prior work or building a small demo site, capped near two hours.

**What we could not find.** Any backend or web take-home prompt. The official project covers mobile only. Nothing here should be read as describing TIDAL or TBD hiring, for which we found no reports.

### Sources

- [Block mobile interview project (square.github.io)](https://square.github.io/microsite/mobile-interview-project), page updated 23 Oct 2025, read 2026-12-13 (loaded in full): employee directory app, about 4-5 hours spread over about a week, stop around 8 hours, evaluation criteria, private submission, two one-hour pairing sessions for candidates who advance; mobile roles only
- Glassdoor interview reviews for Block, software engineer, seen via search, December 2026 (review pages returned 403; review dates not read): a recruiter choice between a take-home and a phone screen, and a take-home followed by an extension interview, coding challenge and system design over about three months, as summarised in snippets: [Block interview listing](https://www.glassdoor.com/Interview/Block-Interview-Questions-E422050.htm), read 2026-12-13
- [interviewing.io: Block/Square interview guide](https://interviewing.io/block-interview-questions), undated, read 2026-12-13 (search snippet only): third-party guide to the loop

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/block-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

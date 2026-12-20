---
company: Plaid
slug: plaid
reported_format: "Take-home sometimes sent before any recruiter conversation; a TypeScript project reviewed and extended onsite (2019); scenario-based tasks for customer success engineers"
time_box: "4-6 hours stated in one 2019 report (over seven years old); one undated report says 10-12 hours"
last_reviewed: 2026-12-13
---

# Plaid take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/plaid](https://thita.ai/take-home-assignments/plaid?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A bank-connection client pulls transactions from a flaky provider. Build a sync module that fetches pages of transactions with a cursor, retries failures, deduplicates records, and keeps a stored cursor so a restart resumes where it left off. Use a fake provider you write.

### Requirements

1. Cursor-based pagination that stops when the provider says there is no more data.
2. Retries with back-off for transient errors; permanent errors stop and report.
3. Idempotent storage: replaying a page never duplicates a transaction.
4. Tests with a scripted fake provider, and `NOTES.md` on webhooks versus polling.

### Stretch goals

- Handle a provider that edits or removes a transaction after the fact.
- Per-account sync state so one failing account does not block others.
- A short customer-facing error message generator for each failure type.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Resume and replay produce the same stored result |
| Design | Provider, retry and storage separated |
| Tests | Scripted failure sequences, no sleeping |
| Communication | Clear user-facing failure messages |

### Time box

Four hours, inside the stated 4-6 hour estimate.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Check environment needs (Docker, runtimes) before you start; one reported task depended on Docker.
2. Write a README that gets a reviewer running in two commands, since feedback is reportedly scarce and submissions may be skimmed.
3. Design for replay: payments data is retried constantly.
4. Show that failures reach the user in plain words.
5. For customer success roles, practise writing a calm technical reply with steps and a next action.
6. Keep the project small enough to extend onsite.
7. Time-box yourself; one undated report says a candidate spent 10-12 hours.

## What candidates report

Plaid candidates describe take-homes with several shapes and one strong theme: little or no feedback after submitting. Dated reports span October 2019 to December 2024 and several are negative; the only report that states a time box is from 2019. Treat the format as team-dependent.

| | |
|---|---|
| Roles | Software engineer, senior data engineer, customer success engineer |
| Stack | A TypeScript project (2019 report); a Docker-based database task (2024 data engineering report) |
| Time box | About 4-6 hours stated in the 2019 report; one undated report says 10-12 hours were spent |
| Deliverable | Working code, reviewed and expanded on during an onsite in one report; client-style written responses for customer success roles |
| How it is graded | Unknown; one report says it was reviewed and extended onsite |

One December 2024 reviewer was sent the take-home before speaking to a recruiter and felt it was a waste of time. Several recent reviewers describe only a rejection email afterwards. A 2019 candidate with a positive outcome describes a manager screen, then the project, then a review on site. A data engineering candidate in 2024 needed a Docker setup that was awkward on a Windows machine, which is a reminder to read environment requirements first. Customer success candidates describe scenarios in which you answer technical issues as a support engineer would.

### Sources

- [Glassdoor interview reviews for Plaid, software engineer, seen via search, December 2026](https://www.glassdoor.com/Interview/Plaid-Interview-Questions-E1156368.htm), read 2026-12-13 (listing page; we could not open reviews): one review, dated December 2024 in the search result, describes a take-home sent before any recruiter conversation
- [Taro: Plaid interview experiences](https://www.jointaro.com/interviews/companies/plaid/), read 2026-12-13 (listing; individual pages returned HTTP 429, so we saw snippets only): a software engineer, Salt Lake City report dated 1 Oct 2019 (accepted offer; TypeScript project, 4-6 hour estimate, reviewed onsite) and a senior data engineer report dated 25 Feb 2024 (Docker-based database assignment); dates come from the report titles
- [PracHub: Plaid customer success engineer take-home](https://prachub.com/interview-experiences/plaid-customer-success-engineer-take-home-with-client-style-scenarios-002c478a55), read 2026-12-13 (undated; the page returned HTTP 403, so a search snippet only): client-style scenarios

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/plaid-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

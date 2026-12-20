---
company: Uber
slug: uber
reported_format: "Varies by role: a multi-page written/analytical homework (data science, one report) or a code take-home after a phone screen (software engineering, several reports)"
time_box: "unknown; one report says a weekend, another a 7-day window to return it"
last_reviewed: 2026-12-13
---

# Uber take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/uber](https://thita.ai/take-home-assignments/uber?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/ledger.py` turns a stream of trip events (requested, started, completed, cancelled) into total fares per rider, in integer
cents. It works when events arrive once and in order. Real event streams do not behave. Make it safe for that and explain your
choices.

### Requirements

1. Keep the fare formula and the in-order behaviour exactly as the baseline tests describe.
2. Write `NOTES.md` covering the invariants you rely on (what makes a trip "completed", when money is owed) and what you would store if this were a database.
3. Add at least three tests of your own, including one that surprises you.

### Stretch goals

- Ignore duplicate events by `id` (`STRETCH=1 make test`).
- Accept events out of order and still produce the right totals.
- Reject a completion that arrives after a cancellation.
- Describe how you would expose the ledger as a small HTTP API and which endpoint needs idempotency keys.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Totals match for in-order, duplicated and reordered streams |
| Design | A clear state machine for a trip; illegal transitions are decided, not accidental |
| Tests | Edge cases first: zero-minute trip, cancelled trip, repeated event |
| Communication | Notes that state assumptions about money and time |

### Time box

Three hours. Stop then and write the notes with what you have.

### How to submit to yourself

```
cd companies/uber/starter
make test                 # baseline passes
STRETCH=1 make test       # stretch tests fail until you handle messy streams
```

Review your notes as if a reviewer had to approve a change to how riders are billed.

## How to stand out

1. Write the trip state machine on paper first and put it in your notes. Money code gets reviewed by its transitions.
2. Treat fares as integers throughout and say where rounding happens. Floating-point cents are a reviewable bug.
3. Decide what a duplicate means (same id, same payload, or conflicting payload) and test each case.
4. Show the one test that failed before you fixed a bug. It proves you ran the code.
5. If the invitation is a written document, lead with the recommendation and keep it short; the one report says three pages.
6. Ask the recruiter what language, what length and whether you present afterwards. One report says there was no presentation; do not assume.
7. Keep the time box. A reviewer comparing a weekend submission to a three-hour one is judging scope control, not volume.

## What candidates report

Uber candidates mention take-homes, but the reports are anonymous, undated or several years old (the one dated source is December 2021) and describe different roles.
We found no official Uber description. Treat everything below as anecdote and defer to your invitation.

| | |
|---|---|
| Roles | Software engineer (several Glassdoor reviews); an entry-level data science role (one Blind post) |
| Stack | Unknown for most reports; one reviewer says they wrote an API with Flask for the first time; one task involved defining a struct and store/retrieve functions for an arena (memory allocation) |
| Time box | Unknown. "A weekend" in one review; "within 7 days after a phone interview" for the return window in another |
| Deliverable | Working code for engineering reports; a written document of about three pages, with no presentation, for the data science report |
| How it is graded | Unknown. One recruiter reportedly said the exercise is given when a hiring manager has doubts but sees potential (single report) |

**What recurs.** The order described most often is recruiter call, then a technical screen (one report: a one-hour coding exercise in
a shared online editor), then a take-home, then a panel or onsite. One reviewer emphasised owning a whole service
end to end rather than solving puzzles. Reported difficulty ranges from average to difficult.

**What is a single report.** The arena task, the Flask API, the three-page homework and the "hiring manager has doubts"
remark each come from one anonymous account. They may describe a team, not Uber as a whole.

### Sources

- [Blind: Uber recruiter sends me take home assignment](https://www.teamblind.com/post/uber-recruiter-sends-me-take-home-assignment-wzrwbslk), posted 2021-12-13, read 2026-12-13 (page loaded): L3 data science role, three-page take-home sent instead of an on-site, recruiter's stated reason. This is a five-year-old, data-science-only report.
- [Glassdoor interview reviews for Uber, software engineer roles](https://www.glassdoor.com/Interview/Uber-Interview-Questions-E575263.htm), seen via search, read 2026-12-13 (review pages not fetched; individual review dates unconfirmed, undated here): a take-home stage after a phone or remote technical screen, a weekend spent on a solution, a homework assignment due within a week of a phone interview, full-stack ownership emphasis

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/uber-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

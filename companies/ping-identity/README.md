---
company: Ping Identity
slug: ping-identity
reported_format: "Anonymous Glassdoor reviews (2014-2025, several cities) describe recruiter and manager screens, technical rounds and, in some, a programming take-home (one multithreading task, one reported at about 10 hours); no official description"
time_box: "Reported only: one take-home described as taking about 10 hours over a weekend; others unspecified"
last_reviewed: 2026-12-13
---

# Ping Identity take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/ping-identity](https://thita.ai/take-home-assignments/ping-identity?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a thread-safe authorization code store, the kind used in an OAuth-style login flow. A client asks the store to issue a single-use code bound to a user, a client id and a redirect URI. Later the client redeems the code. A code expires, can be redeemed once, and if a used code is presented again, every token already issued for it must be flagged as compromised.

### Requirements

1. `issue(user, client_id, redirect_uri, now)` returns an unguessable code (use `secrets`) valid for a configurable lifetime.
2. `redeem(code, client_id, redirect_uri, now)` succeeds once; mismatching client or redirect fails with a generic error that reveals nothing about which field was wrong.
3. A second redemption returns an error and marks the grant as `replayed`, with a way to list affected grants.
4. Expired codes fail and are cleaned up without a background thread: cleanup happens as a side effect of calls.
5. The store is safe under concurrent use; a test starts 50 threads redeeming one code and proves exactly one succeeds.
6. Time is injected; no sleeps in tests.
7. A short design note on locking: why one lock suffices, where it would not.

### Stretch goals

- Per-client rate limiting of `issue`.
- A code-challenge check in the style of PKCE, using a hash of a verifier.
- A pluggable store interface for a shared database, with notes on atomic redemption there.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Single use, expiry and replay flagging behave as specified |
| Concurrency | The 50-thread test would fail without the lock |
| Security | Generic errors, secure randomness, no codes in logs |
| Tests | Boundaries and replay covered, deterministic time |
| Write-up | Locking trade-offs stated honestly |

### Time box

Four hours. The ten-hour weekend one reviewer reports is not a reasonable benchmark; if you are given an open-ended assignment, agree the scope and time with the recruiter first.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask the recruiter whether a take-home applies and how long they expect it to take; one review reports about ten hours.
2. If an assignment is open-ended, send a short note stating your scope before you start.
3. For a concurrency task, include a test that fails without your locking.
4. Treat security details as part of correctness: generic errors, secure randomness, no secrets in output.
5. Refresh the classics reviewers mention: LRU cache, linked lists, and a Java or other language's concurrency primitives.
6. Learn the basics of OAuth 2.0 and OpenID Connect flows; it is the company's domain.
7. If a cognitive or personality assessment precedes the interviews, as some reports say, practise timed aptitude questions ahead of time.

## What candidates report

Ping Identity builds identity and access management products. It has not published its engineering interview steps that we found, and the public reviews span a decade and several offices. They do mention take-home programming assignments often enough to be worth preparing for, but they do not agree on a format.

| | |
|---|---|
| Roles | Software engineers across several locations; one Bengaluru review mentions Java, data structures and low-level and high-level design |
| Stack | Mixed; one review mentions a multithreading task; Java appears in one |
| Time box | One review: a weekend assignment that took about 10 hours; others unspecified |
| Deliverable | A completed programming assignment, in one case a zipped simple coding exercise |
| How it is graded | Unknown |

Reviewers describe an HR or recruiter screen, then a manager or phone interview, then technical rounds, then a take-home or programming assignment, and finally a panel or onsite interview with technical and behavioural parts; the order differs between accounts. Technical questions mentioned include an LRU cache and reversing a linked list. Some reviewers mention a personality or cognitive assessment before interviews. Reported timelines run about two to four weeks. The reviews span 2014 to 2025, so weight recent ones more.

### Sources

- [Glassdoor interview listing for Ping Identity, Glassdoor](https://www.glassdoor.com/Interview/Ping-Identity-Interview-Questions-E380907.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): programming assignment on multithreading (multithreading assignment); weekend take-home of about 10 hours; Bengaluru round on data structures, Java and design; stages and an older zipped coding exercise

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/ping-identity-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

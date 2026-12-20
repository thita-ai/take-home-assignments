---
company: Okta
slug: okta
reported_format: "Take-home reported for senior and staff backend roles (a Node.js token-bucket rate limiter, Oct 2026, followed by a code review); CodeSignal-style rate-limit assessments in other staff reports; a short online assessment for interns"
time_box: "about 2 hours (one Glassdoor review, undated); intern online assessment about 45 minutes (one aced.io report, uncertain)"
last_reviewed: 2026-12-13
---

# Okta take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/okta](https://thita.ai/take-home-assignments/okta?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a session store for a web application, as a library. A session is created at login and stays valid while it is used: it expires after a period of inactivity (the idle timeout) and, however busy, after a fixed lifetime (the absolute timeout). A user may hold only a limited number of sessions at once. Time is always passed in as `now` (whole seconds); the store never reads a clock, and session ids come from an injected `new_id()` function so tests are deterministic.

### Requirements

1. `login(user_id, now)` creates a session and returns its id. Empty or non-string user ids are rejected with a structured error.
2. `check(session_id, now)` returns `{"ok": True, "user_id": ...}` and records the use, or `{"ok": False, "reason": ...}` with one of `unknown`, `expired_idle`, `expired_absolute` or `revoked`. A session whose idle time is exactly the idle timeout is expired; so is one whose age is exactly the absolute timeout. When both apply, report `expired_absolute`.
3. `logout(session_id)` revokes one session and `revoke_user(user_id)` revokes all of that user's sessions. Revoking twice is not an error, and a revoked id reports `revoked` rather than `unknown`.
4. At most `max_sessions` live sessions per user. A login beyond that revokes the least recently used one, and ties go to the older session.
5. Expired and revoked sessions are cleaned up, but cleanup must not change what `check` reports for a session in the meantime, and the store's size stays bounded by what is live plus a bounded record of recent revocations.
6. `active_sessions(user_id, now)` lists live sessions sorted by creation time, then id.
7. `NOTES.md`: how you would log decisions without writing session ids or personal data to the log, and what you would change to share this store across several servers.

### Stretch goals

- A "remember me" login with a longer absolute timeout, set per session.
- Rotate a session id on privilege change, so the old id becomes `revoked` and the new one inherits the age.
- A cap on how many times one session can have its idle time extended.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Boundaries at exactly the timeout, eviction order and revocation reasons all behave as documented |
| Robustness | Bad input returns structured errors and never crashes; repeated revocation is harmless |
| Design | Time and id generation injected; expiry rules in one place |
| Communication | Notes state the rules and the limits plainly |

### Time box

Two hours, matching the take-home length one review gives. Stop there and write the notes.

### How to submit to yourself

No starter for this one. Write tests with `unittest` and run `python3 -m unittest discover -s tests -v`. Include a check at exactly the idle timeout and one second before it, a login that evicts the least recently used session, and a revoked id checked after cleanup has run.

## How to stand out

1. Write the expiry rules in plain words before you code, then test each sentence, including the exact-boundary ones.
2. Handle bad input and repeated revocation on purpose, with structured errors.
3. Keep validation separate from the expiry rules so each is easy to test.
4. If your real assignment is a rate limiter, practise token bucket and sliding-window versions with an injected clock, and be ready to explain every line in a review.
5. Read the staff report's follow-up: expect to fix input validation, status codes and a blocking call in a login endpoint.
6. Never log secrets, session ids or personal data; say what you would log instead.
7. Keep Okta reports apart from Auth0 ones, and ask the recruiter how long evaluation takes.

## What candidates report

Okta reports are a mix of a take-home for senior and staff backend roles, CodeSignal-style assessments and, for interns, a short online assessment. The best-dated source is one October 2026 write-up for a staff backend role; the rest are Glassdoor reviews seen through search. Nothing is official, every report is one person's experience, and a long take-home report we found belongs to Auth0, not Okta. Confidence is low.

| | |
|---|---|
| Roles | Staff backend engineer (Oct 2026 report), senior and staff engineers in Toronto (Glassdoor), software engineer intern (Canada, interview about two years before the page was read) |
| Stack | Node.js and Express in the October 2026 staff report; not stated elsewhere |
| Time box | About 2 hours for a take-home, with a 3-week wait for evaluation (one Glassdoor review, undated); the intern report (aced.io) lists a 45-minute online assessment in its round summary, while its free text attaches 45 minutes to the technical interview, so we call the assessment length about 45 minutes and uncertain |
| Deliverable | Build a configurable token-bucket rate limiter, then explain it in a code review and fix an authentication endpoint (Oct 2026 staff report); a CodeSignal rate-limiting assignment discussed with two engineers (Glassdoor staff reports) |
| How it is graded | Not published. The staff report says the follow-up round asked about the architecture and the code, and about validation, status codes and blocking calls |

The October 2026 staff backend report lists a hiring manager screen, a take-home, a technical round that reviews the take-home and then asks you to fix an `/authenticate` endpoint, and a system design on single sign-on. Glassdoor reviews seen through search describe a rate-limiting assignment on CodeSignal followed by a discussion with two engineers. An intern report (interview about two years before we read it, a 6-week process that spanned the holidays) describes a recruiter screen, an online coding assessment (its round summary says 45 minutes; the page does not say what it covered), a technical interview and an onsite with technical and behavioural rounds. A Glassdoor review for Auth0, which Okta acquired, mentions a much longer take-home; we do not count it as Okta evidence.

### Sources

- [Okta staff backend engineer interview experience, a token-bucket take-home (PracHub)](https://prachub.com/interview-experiences/okta-staff-backend-engineer-interview-experience-a-token-bucket-take-home-and-cross-domain-login), published 2026-10-06, read 2026-12-13: take-home rate limiter in Node.js, code review, authenticate-endpoint fix, SSO design; a single report
- [Okta software engineer intern interview (Exponent, now aced.io)](https://www.aced.io/experiences/okta-software-engineer-intern-interview-d3b4bf), undated (interview about two years before 2026-12-13), read 2026-12-13: online coding assessment listed as 45 minutes in the round summary (the free text attaches 45 minutes to the technical interview, so treat the length as uncertain), the content not stated, a 6-week process
- [Glassdoor interview reviews for Okta, software engineer roles, seen via search, December 2026](https://www.glassdoor.com/Interview/Okta-Interview-Questions-E444756.htm), read 2026-12-13 (search snippets only; reviews have individual dates we did not confirm): a CodeSignal rate-limiting assignment for staff roles; a take-home of about 2 hours with a 3-week evaluation wait
- [Glassdoor interview reviews for Auth0, seen via search, December 2026](https://www.glassdoor.com/Interview/Auth0-Interview-Questions-E1162798.htm), read 2026-12-13 (search snippets only, undated): a long take-home at Auth0, not counted as Okta evidence

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/okta-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

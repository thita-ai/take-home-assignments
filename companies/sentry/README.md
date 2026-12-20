---
company: Sentry
slug: sentry
reported_format: "Unclear: third-party guides say the technical screen may be pair programming or a take-home depending on team; no time box or grading reported"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Sentry take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/sentry](https://thita.ai/take-home-assignments/sentry?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an error grouper. Given a stream of error events, each with a message, an exception type and a stack trace (list of frames: file, function, line), assign each event to an issue group so that the same underlying bug lands in one group even when messages differ (for instance, they contain ids or timestamps). Report, per group, the count, first and last seen, and a representative event.

### Requirements

1. A fingerprint is derived primarily from the exception type and the top in-app frames, with a documented fallback to a normalised message.
2. Message normalisation removes numbers, hex ids and quoted strings.
3. Frames from libraries are ignored for grouping; you define "in-app" by a path prefix list.
4. Tests for two events that must group together and two that must not.
5. `NOTES.md`: how you would handle a flood of one error without overwhelming the system.

### Stretch goals

- Rate limiting per group with a counter that preserves the true total.
- Merging groups after the fact, with history preserved.
- Release tracking: first seen in version X, regressed in version Y.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Grouping rules are consistent and tested on near-duplicates |
| Judgment | A principled choice of what to ignore |
| Robustness | Odd stacks (empty, huge) do not break it |
| Communication | Notes discuss false merges and false splits |

### Time box

Three hours. No take-home time box is reported for Sentry, so this is our choice; shorten it to 60 minutes to rehearse the pairing-style screen the guides describe.

### How to submit to yourself

Create a dozen events by hand where you know the right grouping and check the result; then adversarially add one that fools your fingerprint and write down why.

## How to stand out

1. State your grouping philosophy: prefer false splits or false merges, and why.
2. Handle noise in messages deliberately.
3. Test with near-duplicates, not obvious ones.
4. Discuss volume: sampling and rate limits that keep counts honest.
5. Ask whether your team uses a pairing session or a take-home.
6. If pairing, narrate and keep the code compiling.
7. Be sure sources are about Sentry the error-monitoring company.

## What candidates report

Public evidence on Sentry's take-home is thin and second-hand. One third-party guide (TechPrep, seen as a search snippet) says the technical screen is a 60-minute session that is either a live pairing session or a take-home depending on the team; another guide (techinterview.org, May 2026) describes a 60-minute coding pair and does not mention a take-home. Some Glassdoor reviews mention a take-home, and some Glassdoor results are for a company labelled "Sentry (CA)", which is a different company. Sentry's own site gave us nothing on the process. Confidence is low.

| | |
|---|---|
| Roles | Software engineer; a 2024 senior software engineer review; a sales engineer review (undated, from a Glassdoor search snippet, may be a different function or company) |
| Stack | A guide says the pairing session runs in the team's stack, often Python or TypeScript; not stated for take-homes |
| Time box | 60 minutes for the technical screen per two guides (pairing or take-home); no time box reported for a take-home itself |
| Deliverable | One Glassdoor snippet describes a take-home to build an API that mirrors a core product component; one older report adds customer-response questions to a coding challenge |
| How it is graded | Unknown |

A TechPrep guide says the technical screen takes one of two forms depending on the team. The techinterview.org guide lists a recruiter screen, a 60-minute coding pair and a virtual onsite over 3 to 4 weeks. A 2024 review lists recruiter screen, hiring manager, take-home and final rounds for a senior role. The ClavePrep guide we read is generic: it says engineering funnels often start with an online assessment or a take-home but does not mention Sentry's pairing sessions. A 1point3acres thread titled as a Sentry online assessment exists; its content was not visible to us.

### Sources

- [Sentry's interview process (TechPrep)](https://www.techprep.app/blog/sentry-interview-process), undated 2026 guide, read 2026-12-13 (search snippet only; the fetch was rate limited): 60-minute technical screen as live pairing or take-home depending on team
- [Sentry interview guide (techinterview.org)](https://www.techinterview.org/companies/sentry-interview-guide/), published 2026-05-05, updated 2026-07-12, read 2026-12-13: 60-minute coding pair in the team's stack, no take-home mentioned, 3 to 4 week cycle
- [Sentry hiring process guide 2026 (ClavePrep)](https://claveprep.com/blog/sentry-io-hiring-process-guide-2026), dated 2026-07-26, read 2026-12-13: generic funnel; does not mention Sentry pairing, and take-home appears only as a generic early stage
- [Glassdoor interview reviews for Sentry (sentry.io), seen via search, December 2026](https://www.glassdoor.com/Interview/Sentry-Interview-Questions-E2977.htm), read 2026-12-13 (search snippets only; individual review dates not confirmed): a 2024 senior role with a take-home stage; a take-home to build an API; an older sales engineer review with a coding challenge and customer-response questions
- [Sentry.io software engineer online assessment and interview (1point3acres)](https://www.1point3acres.com/interview/thread/919628), undated, read 2026-12-13 (search snippet only): a thread exists; its content was not seen
- [Glassdoor interview reviews for Sentry (CA), a different company](https://www.glassdoor.com/Interview/Sentry-CA-Interview-Questions-E1622271.htm), read 2026-12-13 (search snippet only): excluded from the picture above; listed so you can recognise the name collision

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/sentry-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Spotify
slug: spotify
reported_format: "No current standard SWE take-home found; older and role-specific reports mention take-homes for data, ML and early API-based tasks"
time_box: "unknown; some reports say a week"
last_reviewed: 2026-12-13
---

# Spotify take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/spotify](https://thita.ai/take-home-assignments/spotify?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

You have a log of listening events: `user,track,ts,seconds_played`. Write a module that produces (a) each user's top five tracks by total seconds, (b) for each track the number of distinct users who played it for at least 30 seconds, and (c) "sessions", where a gap of more than 30 minutes between a user's events starts a new session, reporting the session count per user.

### Requirements

1. Only standard-library Python; the input is an iterator of rows, processed in a single pass where possible.
2. Ties are broken deterministically.
3. Tests with a tiny hand-checked log for each output.
4. `NOTES.md`: how each output would be computed in SQL, and one case where the Python and SQL answers could differ.

### Stretch goals

- Handle events arriving out of order within a user.
- Approximate distinct counts with a small sketch and report its error on your test data.
- Write the three queries in SQL and run them against SQLite.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Sessions and distinct counts match hand-checked examples |
| Data sense | Duplicates, out-of-order events and zero-second plays are handled |
| SQL/Python fluency | The notes map between the two accurately |
| Communication | Edge cases and decisions listed |

### Time box

Four hours, our own figure (no source gives a Spotify time box). If you are on a live path, do the SQL version in 45 minutes as well.

### How to submit to yourself

Run your tests, then check the SQLite version of each output against the Python one on a randomly generated log.

## How to stand out

1. Be fluent in SQL joins and aggregations; the Aced guide says the coding round covers them.
2. Practise ranking and Pandas-style grouping.
3. For the case study, research a real, recent problem in the team's area and bring a structured approach.
4. Prepare examples for the values interview with specifics.
5. Ask your recruiter whether your team uses any take-home; loops vary.
6. State assumptions about data quality before computing anything.
7. Do not treat a 2013 forum report as current; check the invitation.

## What candidates report

For software engineers, we found no current standard take-home at Spotify. Older reports mention take-homes, one built on Spotify's public API, and take-homes for data and machine learning roles. The recent loop is described as live. Confidence is low: the take-home reports are undated snippets from 2013 and 2015, for other roles, and the one readable guide (2026) mentions no take-home.

| | |
|---|---|
| Roles | Software engineer (older reports); data and ML roles (role-specific take-homes) |
| Stack | Python assignment in a 2015 report; Spotify's public API in a 2013 report; Java services and Beam, Spark or Flink experience listed as preferred in a third-party guide |
| Time box | About a week in one 2013 report; one data assignment due within a week |
| Deliverable | An open-ended project; a data analysis |
| How it is graded | Unknown |

The Aced guide we read lists a recruiter screen of about 30 minutes, a technical screen on CoderPad or Mural of 45 to 60 minutes and four onsite rounds: a coding round on SQL joins and aggregations, ranking and Pandas, system design, a case study on a real recent team problem, and a values interview. It states no take-home. It also says loops are team-independent, so processes vary by team.

### Sources

- [Spotify software engineer interview (Aced)](https://www.aced.io/guides/spotify-software-engineer-interview), read 2026-12-13, undated (relative "updated 20 days ago", 2026 footer): stages, no take-home, loops are team-independent so process varies, most roles take 2 to 5 weeks, SQL and Pandas in the onsite coding round
- [Glassdoor interview reviews for Spotify (listing)](https://www.glassdoor.com/Interview/Spotify-Interview-Questions-E408251.htm), read 2026-12-13 (not opened; review snippets seen via search): take-homes of mixed type from 2013 (public API, about a week), 2015 (Python) and undated data and machine learning roles

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/spotify-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

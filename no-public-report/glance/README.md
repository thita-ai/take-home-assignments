---
company: Glance
slug: glance
reported_format: "No take-home found; candidates describe onsite rounds covering current projects, an LRU cache discussion and working code (one 2026 report, one 2022 intern report)"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Glance take-home assignment

## Practice assignment

*No public take-home has been reported for Glance; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/glance](https://thita.ai/take-home-assignments/glance?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a notification digest scheduler for a lock-screen product. Candidate notifications have a user, a topic, a priority and a ready time. Each user has quiet hours and a daily cap. Decide, given a stream of notifications and a clock, which ones are sent now, which are held to the end of quiet hours, and which are dropped or merged into a digest.

### Requirements

1. Nothing is sent during a user's quiet hours; held items go out at the first allowed minute, highest priority first.
2. A user never receives more than the daily cap; lower-priority extras are merged into one digest item per topic.
3. Time is injectable; quiet hours may cross midnight and may differ by time zone.
4. Tests and `NOTES.md` on how you would run this for many users and what you would log.

### Stretch goals

- Per-topic cool-downs (no two items of the same topic within an hour).
- Snooze: a user pauses one topic for a day.
- Replay a day of synthetic traffic and report how many items were sent, held, merged and dropped.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Quiet hours, caps and ordering hold at the boundaries, including across midnight |
| Design | Policy rules separate from the scheduler loop and the clock |
| Tests | Midnight crossing, cap exactly reached, ties in priority |
| Notes | Memory per user and failure modes stated |

### Time box

Three hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Be able to write an LRU cache from memory with a hash map and doubly linked list; one 2026 report mentions it.
2. Prepare a clear five-minute story about your current project; reports say it opens a round.
3. For Android roles, review the activity lifecycle.
4. Practise hard data structure problems; related reports mention them.
5. State the memory bound of every structure you create.
6. Ask the recruiter about the format; we found no take-home.
7. Write code that runs, not just sketches.

## What candidates report

We found no take-home report for Glance (InMobi group). Reports describe onsite rounds and project discussions. This page says so and offers a generic practice task.

| | |
|---|---|
| Roles | SDE-3 (2026), SDE intern (2022) |
| Stack | Android for the intern report; unknown otherwise |
| Time box | Unknown |
| Deliverable | Working code in a round that includes an LRU cache discussion |
| How it is graded | Unknown |

A February 2026 SDE-3 candidate describes onsite rounds where the first covered current project and the second involved an LRU cache discussion plus code. A 2022 intern report describes a first round on Android development and DSA. InMobi reports in the same search describe hard data structure problems, Android lifecycle questions and a bitwise tuple question.

### Sources

- [LeetCode discuss: Glance/InMobi SDE-3 interview experience](https://leetcode.com/discuss/post/7606067/glance-sde-3-interview-experience-by-may-lt9t/), read 2026-12-13 (page blocked our fetch; claim from a search result; February 2026 per the result): onsite rounds with an LRU cache
- [LeetCode discuss: Glance (InMobi) SDE intern, Feb 2022](https://leetcode.com/discuss/interview-experience/1833728/glance-inmobi-sde-intern-feb-2022-selected), read 2026-12-13 (page not opened; search result only; February 2022): Android and DSA first round
- [Glassdoor interview reviews for InMobi, seen via search, various dates](https://www.glassdoor.com/Interview/InMobi-Interview-Questions-E373348.htm), read 2026-12-13 (listing page; individual reviews not opened): related group company, hard data structure problems and further question types

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/glance-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Datadog
slug: datadog
reported_format: "Take-home between a coding screen and a final round, per anonymous Glassdoor reviews; topics include an HTTP access-log monitor"
time_box: "not stated by Datadog; reviews range from a few hours to 10-12 hours, one mentions a 7-day window"
last_reviewed: 2026-12-13
---

# Datadog take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/datadog](https://thita.ai/take-home-assignments/datadog?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/bookings.py` reads booking lines such as `atlas 09:00 10:30 priya` (room, start, end, owner) for one day. The baseline parses lines and totals booked minutes per room, but double counts overlapping bookings and cannot report clashes.

### Requirements

1. Keep the baseline tests green: malformed lines, including an end that is not after the start, are skipped.
2. `conflicts(lines)` returns `(room, i, j)` for every pair of overlapping bookings in the same room, where `i < j` are 0-based input positions. Back-to-back bookings (one ends when the next starts) do not overlap.
3. `booked_minutes` counts each minute of a room once, however many bookings cover it.
4. `peak_occupancy(lines)` returns the maximum number of simultaneous bookings across all rooms and the maximal intervals where it holds.
5. Input may arrive in any order. `NOTES.md`: complexity of your approach, and what changes for a million bookings.

### Stretch goals

- `free_slots(lines, room, day_start, day_end)` lists the gaps as `(start, end)` minutes.
- `first_free(lines, room, minutes, day_start, day_end)` returns the earliest start of a gap that fits.
- Describe, in prose only, how you would reject a clashing booking online instead of reporting it afterwards.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Exact boundary behaviour (half-open intervals) and no double counting |
| Design | Sorting plus a sweep, or merged intervals, rather than comparing everything with everything where avoidable |
| Tests | Empty input, one booking, garbage lines, identical bookings, boundary minutes |
| Communication | Notes on complexity and an honest "what I did not do" list |

### Time box

Three hours; many reviews of the real loop report effort running well past a stated limit, so practise stopping on time and listing what you would do next.

### How to check yourself

```
cd companies/datadog/starter
make test                 # baseline passes; requirement and stretch tests are skipped
STRETCH=1 make test       # requirement and stretch tests fail until you build them
```

Requirements 2 to 4 are the `Requirements` tests; `free_slots` and `first_free` are the `Stretch` tests.

## How to stand out

1. Document the project like a product: install, run, example output, limits. Reviews say reviewers expect robust and documented code.
2. State your interpretation of ambiguous requirements (inclusive interval ends, malformed input) in the README before the code.
3. Choose a data structure deliberately and explain it. An all-pairs loop that works but is quadratic invites a follow-up.
4. Test the unglamorous inputs: empty file, a single line, garbage lines, a hundred identical bookings.
5. Say what you would improve. One reviewer advises being explicit about what you would change in your own documentation.
6. Watch the clock. Reviews report effort exceeding estimates; submit something clean at the stated limit and list the rest as follow-ups.
7. Ask whether the follow-on interview discusses the take-home, and prepare a short tour of the code.

## What candidates report

Anonymous reviews describe a Datadog take-home between a phone screen and the final loop, with topics such as an HTTP monitor for an access log. We found no official Datadog description.

| | |
|---|---|
| Roles | Software engineer (reviews span about 2019 to 2026 and several offices) |
| Stack | Language of your choice is implied but not confirmed; reports stress robust, documented code |
| Time box | Not stated by Datadog. Reviews range from about half a day to 10-12 hours; one candidate was told to finish within 7 days |
| Deliverable | Code plus documentation; reviewers reportedly read the README |
| How it is graded | Not published; candidates say robustness and documentation matter, and one received detailed feedback after a rejection |

**What recurs.** Reviews seen via search (Glassdoor interview listing for Datadog, December 2026) place a take-home after a recruiter or coding screen and before a final round that mixes coding, system design and a hiring manager conversation. Several reviews describe the task as an HTTP monitor or a utility that monitors an HTTP access log file; others mention a system load monitor.

**What is one report.** One review puts the task at 7 days to return it. One report mentions a "top 25" fetch-over-HTTP task; our latest search did not re-confirm it, so treat it as unverified. Feedback varies: one candidate got detailed feedback, another heard nothing. Dates range widely and individual reviews could not be opened, so the task may have changed.

### Sources

- [Glassdoor interview reviews for Datadog, software engineer, seen via search](https://www.glassdoor.com/Interview/Datadog-Interview-Questions-E762009.htm), 2026-12-13, listing page; individual reviews not opened, dates between about 2019 and 2026: HTTP access-log monitor, load monitor, 7-day window, effort ranges, mixed feedback

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/datadog-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

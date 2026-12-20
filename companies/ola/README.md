---
company: Ola
slug: ola
reported_format: "A live machine-coding or low-level design round (reported at about 60 minutes over screen share), followed by a high-level design round; no take-home found"
time_box: "About 60 minutes for the machine-coding round in one 2021 report"
last_reviewed: 2026-12-13
---

# Ola take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/ola](https://thita.ai/take-home-assignments/ola?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the matching core of a ride service. Drivers report their location and availability. A rider requests a ride from a point. The service assigns the nearest available driver within a maximum distance and marks that driver busy until the trip ends.

### Requirements

1. `update_driver(driver_id, x, y, available)` and `request_ride(rider_id, x, y)` returning a driver id or `None`.
2. Nearest means smallest straight-line distance; ties break by the lower driver id so results are deterministic.
3. A grid index: bucket drivers into square cells so a request searches the nearby cells first and widens ring by ring, not all drivers.
4. `end_trip(rider_id)` frees the driver at the trip's end location.
5. A driver who updates while busy keeps their busy state.
6. Tests compare the grid search with a brute-force search on a random but seeded set of drivers.

### Stretch goals

- Surge multiplier: a function of requests and free drivers within a cell over the last N minutes, given a fake clock.
- Cancellation with a time limit after which the driver is released.
- A pooled-ride mode that lets two riders share a driver when their routes are within a tolerance.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Matches brute force on random data; deterministic ties |
| Design | Index, matching policy and state are separate classes |
| Complexity | Ring search stops as soon as no closer driver can exist |
| Tests | Edge of a cell, no drivers, all busy, driver moves cells |
| Communication | Notes explain the cell size choice and the ring stopping rule |

### Time box

Sixty to ninety minutes for the core, as a machine-coding round; a further hour for stretch.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`. Do the first pass with a timer and screen share your own work to a friend or a recording.

## How to stand out

1. Confirm whether your round is live or take-home. The reports describe live ones, but ask.
2. In a 60-minute round, spend the first five minutes on entities and the interface, then code.
3. Talk through the design while typing, since the round is on a shared screen.
4. Pick one clear data structure for the hot path and say why, for example a grid for nearest search.
5. Run an example end to end before the final ten minutes.
6. Be ready for the HLD round that follows: location updates at scale, matching latency and what happens when a driver goes offline.

## What candidates report

This page is about Ola the ride-hailing company (ANI Technologies), not Ola Electric, which runs its own hiring. We found no take-home report. Candidates describe a machine-coding or low-level design round done live, then a high-level design round. The reports are from 2021 and 2022, so they may be out of date.

| | |
|---|---|
| Roles | SDE-1 and SDE-2 (GeeksforGeeks, Naukri Code360 and LeetCode Discuss write-ups, 2021 and 2022) |
| Stack | Language of your choice in the reports; no framework mentioned |
| Time box | About 60 minutes for machine coding in a May 2021 report |
| Deliverable | Working code on a shared screen |
| How it is graded | Unknown |

The May 2021 SDE-1 report calls its 60-minute round a machine coding or LLD round done by video with screen sharing, followed by an HLD round. Tasks mentioned include parsing a JSON structure and designing an API rate limiter. An August 2021 SDE-2 report calls a round labelled DSA "a kind of machine coding" where two problems were offered and the candidate chose one. Another report lists a machine-coding round with two medium problems on trees and linked lists, a system design question and a manager round. Counts of rounds vary between accounts. We read snippets only and found nothing from 2025 or 2026.

### Sources

- [Ola Interview Experience for SDE 2, GeeksforGeeks](https://www.geeksforgeeks.org/ola-interview-experience-for-sde-2/), published 2021-08-11, read 2026-12-13: a DSA round described as machine coding, with a choice of two problems
- [Ola interview experience, SDE-1, May 2021, Naukri Code360](https://www.naukri.com/code360/interview-experiences/ola/ola-interview-experience-sde-1-may-2021-exp-0-2-years-999), undated, seen via search 2026-12-13 (snippet only): a 60-minute machine coding or LLD round, then HLD
- [OLA SDE offer, five rounds, LeetCode Discuss](https://leetcode.com/discuss/interview-experience/1523511/ola-sde-offer-5-rounds), undated, seen via search 2026-12-13 (snippet only): machine coding with two medium problems, a design question and a manager round

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/ola-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

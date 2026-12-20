---
company: Grab
slug: grab
reported_format: "Take-home reported in sparse mixed sources (Singapore software engineer, July 2025, search summary only; older 2019 data engineer geohash task)"
time_box: "unknown for software engineer; data engineer assessment about 2 hours"
last_reviewed: 2026-12-13
---

# Grab take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/grab](https://thita.ai/take-home-assignments/grab?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A bike-share operator has stations at `(lat, lon)` with a changing count of available bikes. Implement a `StationIndex` with `add_station(id, lat, lon, bikes)`, `set_bikes(id, bikes)` and `nearest(lat, lon, k, min_bikes)`, which returns the `k` closest stations that have at least `min_bikes` bikes, with their distances in metres. Use a spatial index you build (for example a uniform grid with ring-by-ring search) rather than scanning every station, and compare it with a brute-force version.

### Requirements

1. Distances use the haversine formula, with tests against two or three values you compute by hand.
2. `nearest` does not scan all stations when the city is large; explain how many grid cells you visit and why that is enough to be correct.
3. Updates to bike counts take effect immediately in results, with no rebuild.
4. A test script with a fixed seed that checks the index against brute force on random stations and queries.
5. `NOTES.md`: how this would work as a service with many updates per second, and where state lives.

### Stretch goals

- Stations near the edge of the grid and near the 180-degree meridian behave correctly.
- Return results within a maximum walking distance only, with an empty list when none qualify.
- Batch queries: answer 10,000 queries faster than 10,000 independent calls, with a measurement.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Distances and grid-cell boundaries are right |
| Spatial thinking | The index visits few cells and is provably correct |
| Testing | Matches brute force on random data |
| Communication | Notes show how to productionise |

### Time box

Four hours. No source gives a software engineer take-home time box; this is practice pacing.

### How to submit to yourself

Run the random comparison against brute force with the committed seed and confirm zero differences.

## How to stand out

1. Implement the spatial index yourself and test it on cell boundaries.
2. Compare every fast routine with a brute-force one on random inputs.
3. Explain why your ring search stops where it does.
4. Show you know the update-heavy service model: small state, immediate updates.
5. Learn some Go basics if you apply to a Go team.
6. Ask whether a software engineer take-home applies to your role.
7. Keep your submission reviewable: reports mention reviewers skimming code.

## What candidates report

Grab, the Southeast Asian superapp, has sparse and mixed candidate reports: a 2025 Singapore software engineer take-home of coding problems followed by live rounds, and 2019 data engineer take-homes about ride supply and demand by geohash. Confidence is low: the 2025 report and the Glassdoor reviews are known to us only from search summaries because the pages blocked reads, and the data engineer reports are from 2019.

| | |
|---|---|
| Roles | Software engineer (Singapore, July 2025); data engineer (2019 reports) |
| Stack | Go is Grab's main service language, per its engineering blog (posts from 2016 and 2018); the take-home stack is not stated |
| Time box | Not stated for software engineers; a separate data engineer assessment is described as about 2 hours of Python and SQL |
| Deliverable | A take-home exam of coding problems (software engineer); a system computing surge and congestion factors per geohash, with data sent through a pipeline such as Kafka (older data engineer reports) |
| How it is graded | Unknown; one candidate felt reviewers looked at very little of their code |

The 2025 Jointaro summary says the take-home exam was followed by live technical rounds with lead or senior engineers, and that many candidates fail it, which is an unquantified claim from one report. Grab's engineering blog (the two posts we read are from 2016 and 2018) describes a migration from Rails and Node to Go and a homegrown Go microservices framework called Grab-Kit.

### Sources

- [Grab software engineer, Singapore, July 2025 (Jointaro)](https://www.jointaro.com/interviews/companies/grab/), read 2026-12-13 (company listing only; the page returned 429 when fetched, and the report is known to us only from a search summary dated July 2025): a take-home exam then live technical rounds with lead or senior engineers; we could not confirm the exact post, so no post ID is cited
- [Grab interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Grab-Interview-Questions-E958580.htm), read 2026-12-13 (search snippets only, 2019 per the snippets): Glassdoor interview reviews for Grab, data engineer, describe geohash surge take-homes; we could not confirm which review says which, so no review ID is cited
- [Introducing Grab-Kit (Grab engineering)](https://engineering.grab.com/introducing-grab-kit), read 2026-12-13, published 8 June 2018: a framework for building Go microservices, released November 2017
- [Zero-downtime migration (Grab engineering)](https://engineering.grab.com/zero-downtime-migration), read 2026-12-13, published 19 October 2016: moving from a Rails and Node stack to Go, one endpoint at a time

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/grab-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

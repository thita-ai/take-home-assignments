---
company: SpaceX
slug: spacex
reported_format: "Take-home coding task of roughly 2 to 6 hours, sometimes with a multi-day window, after a recruiter screen (anonymous reports)"
time_box: "2 to 6 hours of work reported; 48-hour windows mentioned"
last_reviewed: 2026-12-13
---

# SpaceX take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/spacex](https://thita.ai/take-home-assignments/spacex?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a tool that reads a telemetry file and reports sensor health. Each line is `time_ms,sensor_id,value` with `value` possibly blank or `NaN`. Write the tool in a language of your choice. It should be fast enough for a million lines and honest about bad data.

### Requirements

1. Parse the file in a streaming way; do not load it all into memory.
2. For each sensor report count, min, max, mean, and number of invalid samples (blank, NaN or unparsable).
3. Detect gaps: any run where consecutive valid samples are more than a configurable number of milliseconds apart; report the gap start and length.
4. Detect stuck sensors: the same value repeated for more than N consecutive valid samples.
5. Print a stable, sorted report and exit non-zero if any sensor has a gap or is stuck. Include a README stating assumptions about out-of-order timestamps.

### Stretch goals

- Support multiple input files merged by time.
- Report the percentile of values per sensor with bounded memory.
- Add a small C or C++ version of the hot loop and compare timings honestly.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Gap and stuck detection on boundaries; bad data never crashes it |
| Performance | Streaming and linear; you measured on a large file |
| Tests | Edge cases and a generated large input |
| Communication | Assumptions stated, a timing table, limits |

### Time box

Four hours, the middle of the reported range.

### How to submit to yourself

There is no starter for this company, since the reported stack varies. Write your own tests and a generator for a million-line file. Self-check list:

- an empty file and a file with only garbage produce a clean report;
- a sensor with all values identical for N+1 samples is flagged stuck, N samples is not;
- a gap exactly equal to the threshold is not reported, one millisecond more is;
- timing for a million lines is recorded in your README.

## How to stand out

1. Ask the recruiter for the language and time limit. Reports vary from three hours to two days, so do not guess.
2. Make the solution handle real-world mess: blanks, malformed lines, repeated timestamps. Reports call the task realistic.
3. Measure performance on a large generated input and put the numbers in the README.
4. Keep the code simple and readable. Engineers reportedly review the submission before deciding.
5. If C++ is mentioned, compile with warnings on and run a sanitizer; say that you did.
6. Write down your assumptions on units, ordering and tolerances. Aerospace work cares about them.
7. Do not exceed the stated limit by a lot. Submit a smaller correct tool with clear notes instead.

## What candidates report

Anonymous reviews describe a SpaceX take-home or timed coding test after the recruiter call, with tasks such as parsing a file for a DNA-like sequence. Times and content vary widely by team and year. We found no official description.

| | |
|---|---|
| Roles | Software engineer and software intern reports; some mention a C++ exam |
| Stack | Often C++ or Python; varies by team |
| Time box | About 2 to 6 hours of work reported; two-day windows mentioned |
| Deliverable | Working code, reviewed by engineers before the next round (reported) |
| How it is graded | Not published; one candidate says it was a realistic problem rather than a LeetCode style question |

**What recurs.** Reviews describe a recruiter phone screen, then a take-home or timed coding task, then a technical interview, sometimes a live coding round, then an onsite. Some say engineers reviewed the submission before the next step.

**What is one report.** A file-parsing task: find a matching DNA sequence in a text file and print it in a requested format. An aerospace-flavoured project for an intern that needed little physics. A six-hour limit for one candidate, two days for another, three to four hours for others. One person called it the hardest coding task they had seen; another found it a realistic problem, unlike LeetCode. We use these as shapes, not predictions.

### Sources

- [Glassdoor interview listing for SpaceX, Glassdoor](https://www.glassdoor.com/Interview/SpaceX-Interview-E40371.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): process description for a backend role; take-home details and time; assessment format

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/spacex-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

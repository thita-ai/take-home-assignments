---
company: Nvidia
slug: nvidia
reported_format: "Team-dependent: a home assignment before the interview (scripting, parallel programming or C/CUDA), reported by some candidates"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Nvidia take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/nvidia](https://thita.ai/take-home-assignments/nvidia?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Count requests per status code and per endpoint across a large set of web-server log chunks, in parallel, then explain performance. Write a function `count_logs(chunks, workers)` where each chunk is a list of lines like `GET /search 200 12ms`, returning a mapping from `(endpoint, status)` to a count, plus a benchmark script. The goal is a correct, measured and well-explained parallel design, not a record time. You may use any language; if you choose C or C++, use threads and no GPU.

### Requirements

1. Correct counts for any input, including no chunks, empty chunks and malformed lines (count them separately, do not crash).
2. Give each worker its own local counts and merge them at the end, so the result is the same however chunks are scheduled.
3. A benchmark that reports time for 1, 2, 4 and 8 workers on the same input and prints speed-up against one worker.
4. Explain in `NOTES.md` why speed-up is or is not close to linear on your machine (global interpreter lock, memory bandwidth, chunk size, merge cost, startup cost).
5. Say what you would change if the merged counts no longer fit in memory.

### Stretch goals

- Reuse a worker pool across calls and show the startup cost saved.
- Replace per-worker merging with one shared locked map and measure the contention.
- Port the inner loop to C and compare.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Same counts as a serial version; malformed lines counted, never fatal |
| Design | Chunking choice justified; no shared mutable state without reason |
| Measurement | A table with numbers, same input across runs |
| Communication | Honest explanation of results, including disappointing ones |

### Time box

Four hours.

### How to submit to yourself

There is no starter for this company because the reported stacks differ by team. Write tests with your language's standard framework. Self-check list:

- serial and parallel results are identical on 100 random inputs;
- empty input returns an empty mapping;
- the merged result is the same with 1 worker and 8 workers;
- your benchmark prints a speed-up table and your notes explain it.

## How to stand out

1. Ask which language the assignment uses. Reports run from Python scripting to CUDA C, so preparing for the wrong one wastes the week.
2. Measure before explaining. A table of timings is more convincing than a claim about speed-up.
3. For C or C++ tasks, compile with warnings on and run a sanitizer, and say so in the README.
4. For parallel code, say what could go wrong (data races, false sharing, ordering) and what you did about it.
5. State numerical tolerances if you use floats; reviewers on compute teams notice.
6. Be ready for the interviews to dig into the assignment, since reports show it comes before a day of interviews.
7. If a video interview asks you to bring code you are working on, choose something you can explain end to end.

## What candidates report

Candidate reports say some Nvidia teams send a home assignment, and the tasks they mention are quite different from each other: a network topology script, a parallel programming exercise, basic C, and a CUDA matrix-vector product. There is no official description.

| | |
|---|---|
| Roles | Software, deep learning software and GPU engineer reports |
| Stack | Python scripting, C and C++, CUDA C depending on the team |
| Time box | Unknown in the sources we found |
| Deliverable | Code, followed by interviews that may include discussion of it |
| How it is graded | Not published |

**What recurs.** Reviews place a home assignment or home exam early, then a day of interviews and a manager interview. The assignment's subject follows the team: scripting for infrastructure-flavoured roles, parallel programming and C++ for deep learning software roles, basic C for a GPU role.

**What is one report.** A network topology task in a scripting language; a take-home on parallel programming in a second round followed by a C++ round (2022); CUDA C for a matrix-vector product; a video interview where the candidate shows code they are working on. Timelines range from three weeks to about two months. We found no official source.

### Sources

- [Glassdoor interview listing for Nvidia, Glassdoor](https://www.glassdoor.com/Interview/NVIDIA-Interview-E7633.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): home assignment then interviews; parallel programming take-home
- [NVIDIA software engineer interview guide (Exponent)](https://www.tryexponent.com/guides/nvidia-software-engineer-interview), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): stage outline from a prep site
- [Nvidia interview process and questions (interviewing.io)](https://interviewing.io/nvidia-interview-questions), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): guide based on conversations with engineers in 2024

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/nvidia-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

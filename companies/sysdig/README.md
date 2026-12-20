---
company: Sysdig
slug: sysdig
reported_format: "No take-home found. Reviews describe HR and manager conversations, a technical interview with a senior engineer including a coding exercise (Go in a Milan report, Java with Spring follow-ups in a San Francisco report), then a director and a final HR conversation"
time_box: "Not applicable; live coding"
last_reviewed: 2026-12-13
---

# Sysdig take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/sysdig](https://thita.ai/take-home-assignments/sysdig?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Process a stream of process and file events and report which rules matched.

### Requirements

1. An event has a timestamp, process name, process id, parent id, event type (`exec` or `open`) and a path.
2. A rule has a name, an event type, an optional process name, a path prefix and an optional "parent process name".
3. Parent lookup uses the events seen so far (the process tree); an unknown parent never matches a rule that requires one.
4. Output matches in event order, with the rule name and the event.
5. A rule can include an exception list of path prefixes that suppress the match.
6. Tests: a shell spawned by a web server, an exception that suppresses, an event whose parent has not been seen, and events with identical timestamps.

### Stretch goals

- A rate limit: report a rule at most once per process per minute.
- Match with simple glob patterns, avoiding regular expression backtracking.
- Process the stream with constant memory per process.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Process tree handled, exceptions, ordering |
| Performance | Indexed lookups, not a scan per event |
| Tests | Missing parent and tie cases |
| Reasoning | Notes on memory growth and pid reuse |

### Time box

Two hours for the core.

### How to submit to yourself

Replay a randomly generated stream through a naive version and your fast one and compare.

## How to stand out

1. Prepare for a live coding exercise in your strongest language; reports mention Go and Java.
2. For systems roles, revise processes: fork, exec and execv were asked in one report.
3. For senior C++ roles, be able to implement a shared pointer class, with reference counting and thread safety discussed.
4. Be ready for system design after coding.
5. Review containers, Kubernetes and system calls, which are the product's domain.
6. Expect several conversations with managers and a director; prepare motivation and examples.
7. Ask your recruiter about the stages; one report mentions a drawn-out process.

## What candidates report

Sysdig sells cloud security and runtime visibility for containers and Kubernetes. We found no public report of a take-home. Reports describe a series of conversations and a live coding exercise; all of it is anecdotal.

| | |
|---|---|
| Roles | Software engineer, senior software engineer (Milan and San Francisco reports) |
| Stack | Go in one Milan report, Java with Spring in a San Francisco report; C++ topics (a shared pointer class) for a senior role |
| Time box | Not applicable; whole processes reported at about four weeks to two months |
| Deliverable | Code written during a technical interview |
| How it is graded | Not stated |

**What recurs.** An HR conversation, an engineering manager conversation, a technical interview with a senior engineer, a director of engineering interview and a final HR conversation about the offer.

**What is a single report.** The April 2023 Milan interview with a coding exercise in Go and follow-up questions; a San Francisco exercise in Java with Spring-based follow-ups; questions on sorting strings and binary trees; a mix of coding, system design and process calls (fork, exec, execv) and implementing a shared pointer class for a senior role; a 2017 account describing a drawn-out process.

**What we could not find.** A take-home or any recent official description.

### Sources

- [Glassdoor interview reviews for Sysdig](https://www.glassdoor.com/Interview/Sysdig-Interview-E956879.htm), software engineer and senior software engineer, seen via search, read 2026-12-13 (pages not opened, review-specific IDs dropped; review dates 2017 to 2025 as shown in search results, including an April 2023 Milan report and a December 2024 senior report): stages, Go and Java exercises, fork/exec, shared pointer, timeline range

No Sysdig careers or engineering page describing the process was found; the stage list is therefore anecdotal.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/sysdig-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

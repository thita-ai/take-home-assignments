---
company: Honeycomb
slug: honeycomb
reported_format: "Official job posting: a technical take-home exercise plus a 30-minute call to talk through your work; third-party guide says a paid async work sample of about 3 hours"
time_box: "not timed; about 1.5 hours suggested (a Glassdoor review); about 3 hours (a third-party guide)"
last_reviewed: 2026-12-13
---

# Honeycomb take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/honeycomb](https://thita.ai/take-home-assignments/honeycomb?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a tiny trace analyser. Input is a list of spans, each with `trace_id`, `span_id`, `parent_id` (or none), `service`, `start_ms` and `duration_ms`. Produce, for a given trace, a text tree of the spans and the critical path (the chain of spans whose durations explain the end-to-end time). Use any language, about 1.5 to 3 hours.

### Requirements

1. Reconstruct the tree for a trace; handle spans whose parent is missing by attaching them under a synthetic `<missing parent>` node.
2. Print the tree with indentation, service names and durations, children ordered by start time.
3. Compute the critical path: starting at the root, repeatedly follow the child that finishes last, and report self time (duration minus time covered by children) for each span on the path.
4. Handle overlapping children without double counting their covered time.
5. A README with your assumptions, the algorithm for covered time, and what you would measure first if traces were a million spans long.

### Stretch goals

- Report the top three services by total self time across a set of traces.
- Detect clock skew where a child starts before its parent.
- Stream spans and emit a trace when it has been idle for a given time, using an injected clock.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Tree, critical path and self time on overlaps and missing parents |
| Design | Separate parsing, tree building and analysis |
| Tests | Overlapping children, orphans, a single span, clock skew |
| Communication | Notes explain reasoning, since the call is about your decisions |

### Time box

Two hours (between the 1.5 and 3 hour figures reported).

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- a trace with one span prints one line and its critical path is itself;
- two children overlapping in time: covered time is the union, not the sum;
- an orphan appears under the synthetic node, not dropped;
- the critical path follows the child that ends last;
- you can explain each choice in a 30-minute call.

## How to stand out

1. Prepare for the 30-minute discussion. The official posting says the call is about your decisions, so write down yours as you go.
2. Do not stretch the exercise. A review says it was untimed with about 1.5 hours suggested; submit something focused and explain what you left out.
3. Show how you think: a short README on approach, assumptions and alternatives you rejected.
4. Test the dull edge cases: empty trace, orphan spans, overlapping children.
5. If the role involves C++, review language fundamentals such as virtual tables and return value optimisation; one 2025 review mentions them.
6. Prepare a past project to discuss in depth, since a guide mentions a project deep dive.
7. Use domain knowledge lightly: you do not need to know the product, but knowing what a trace is helps.

## What candidates report

A Honeycomb job listing on Lever says the process includes a technical take-home exercise and a call with the team to talk through your work and decision-making. Candidate reviews and a third-party guide give different time estimates. The Lever listing no longer loads (it returned not found when re-checked on 2026-12-13), so the official wording is known only from a search snippet; the reviews are recent but anonymous.

| | |
|---|---|
| Roles | Full stack, backend and C++ engineer reviews |
| Stack | Depends on the role; one 2025 report mentions C++ questions on virtual tables and return value optimisation |
| Time box | Not timed; about 1.5 hours suggested (review); about 3 hours and paid (third-party guide) |
| Deliverable | Your solution, discussed in a 30-minute call (official posting) |
| How it is graded | Official posting: not about how far you get, but how you think about and approach problems |

**Official.** A Lever listing for a mid-level full stack engineer says the process includes a technical take-home exercise and a 30-minute call with the team to talk through your work and decision-making process, and that it is not about how far you get but how you think about and approach problems.

**Anecdotal.** A third-party guide lists a loop of a paid asynchronous work sample (about three hours), pair programming, system design and a past project deep dive. Glassdoor reviews from Toronto and New York in 2024 and 2025 say the take-home was not timed and suggested about 1.5 hours, and that final interviews included a technical session going over the take-home.

### Sources

- [Midlevel full stack software engineer listing (Honeycomb on Lever)](https://jobs.lever.co/honeycomb/09612538-a7fc-42d5-b822-fdffc5be6614), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): official wording about a take-home and a 30-minute call
- [Honeycomb interview guide 2026 (TechInterview)](https://www.techinterview.org/companies/honeycomb-interview-guide/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): third-party loop outline with a paid work sample
- [Glassdoor interview reviews for Honeycomb](https://www.glassdoor.co.in/Interview/Honeycomb-Interview-E3970329.htm), seen via search snippets 2026-12-13, individual reviews undated: untimed take-home, about 1.5 hours suggested

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/honeycomb-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

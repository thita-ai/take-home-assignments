---
company: Directi
slug: directi
reported_format: "Mostly live coding rounds; one 2019 SDE-1 report mentions a machine-coding style round and prep around front-end prototypes; older reports describe MCQ tests"
time_box: "Unknown"
last_reviewed: 2026-12-13
---

# Directi take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/directi](https://thita.ai/take-home-assignments/directi?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory domain registrar. Customers register a domain name for a number of years, renew it, let it lapse, and may restore it during a grace period. Other code asks whether a name is available at a given time.

### Requirements

1. `register(name, owner, years, now)` fails if the name is taken. Names are normalised to lowercase and validated (labels of letters, digits and hyphens, no leading or trailing hyphen, the total length limit you choose and state).
2. `renew(name, owner, years, now)` extends from the current expiry, and only the owner may renew.
3. States by time: active, then a grace period of 30 days after expiry where only the owner can renew, then a redemption period of 30 days with a higher fee, then released and available. Make the lengths configurable.
4. `is_available(name, now)` and `status(name, now)` derived from a clock that tests control, with no background threads.
5. A fee schedule object, so the fee for registration, renewal and redemption is not buried in the logic.
6. Tests that walk a domain through every state boundary, including exactly at each boundary instant.

### Stretch goals

- A transfer to another owner with a lock period after registration.
- A bulk availability check for many names in one call.
- A per-owner rate limit on registrations, with a fake clock.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | State derived from time and stored dates; boundaries are exact |
| Design | Clock and fees injected; states are an explicit enum |
| Validation | Name rules are tested with both good and bad names |
| Tests | Every boundary, owner checks, case-insensitive names |
| Communication | Notes state the boundary convention (inclusive or exclusive) |

### Time box

Two to three hours, which is also a fair size for a machine-coding round.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`. Practise it twice: once with notes, once timed with no search.

## How to stand out

1. Ask what language and framework you may use, since a front-end flavoured machine-coding round is mentioned in one report.
2. Be ready to write debounce and throttle from scratch, including a promise-based version.
3. Treat machine-coding as design under a clock: define entities, then interfaces, then behaviour, and keep each class small.
4. Run your own code with a couple of examples before you say you are done.
5. Explain your approach before writing, as reviewers describe a discuss-then-code pattern.
6. Build a few medium-sized projects end to end; the 2019 candidate's own advice was to do several of that size.

## What candidates report

Directi, the Indian internet group behind businesses such as Radix and Media.net, shows up in candidate reports with rounds that are mostly live: written screens in older years, then coding with an interviewer. We found no clear take-home report. One 2019 account mentions machine-coding style preparation. This page keeps that distinction and gives an original practice task on a domain registrar, close to the group's business.

| | |
|---|---|
| Roles | SDE-1 (a 2019 Naukri report), campus and general engineering (Glassdoor, 2014 to 2017 and later) |
| Stack | One report mentions Node.js and a Redux-store style architecture as preparation; otherwise unknown |
| Time box | Unknown |
| Deliverable | Running code written during interview rounds |
| How it is graded | Unknown; reviewers describe discussing an approach, then writing running code |

The 2019 SDE-1 report lists five rounds, and its author prepared for machine-coding rounds with a Redux-style store and prototyping a Node.js engine. Face-to-face rounds in that report included building a tagging feature in the style of a social network and implementing debounce and throttle, including throttling with promises. Older Glassdoor reviews describe a multiple-choice written round on Unix, operating systems and programming, then coding rounds where you explain the approach and then write running code. One reviewer mentions a socket programming question. All sources are anonymous, dated and read as search snippets.

### Sources

- [Directi interview experience, Naukri Code360, February 2019](https://www.naukri.com/code360/interview-experiences/directi/interview-experience-by-rahul-rana-feb-2019-exp-0-2-years-183), undated, seen via search 2026-12-13 (snippet only): five rounds, machine-coding preparation, tags feature, debounce and throttle
- [Glassdoor interview listing for Directi, Glassdoor](https://www.glassdoor.com/Interview/Directi-Interview-Questions-E250446.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): written MCQ round then coding rounds in the older campus-era process; coding round format and a socket programming question, as summarised by the search tool

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/directi-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

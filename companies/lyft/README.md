---
company: Lyft
slug: lyft
reported_format: "Varies: a timed take-home after a live coding session, a transportation-optimisation challenge, and a data-science dataset task"
time_box: "one report says 6 hours; another says it ran far longer than advertised"
last_reviewed: 2026-12-13
---

# Lyft take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/lyft](https://thita.ai/take-home-assignments/lyft?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/pricing.py` computes a trip fare. Implement `surge_multiplier(requests, drivers, cap)` for a zone, then write a
simulation that shows your multiplier keeps wait times reasonable without runaway prices.

### Requirements

1. Multiplier is 1.0 when supply meets demand, rises with the demand/supply gap, and never exceeds the cap.
2. Handle zero drivers.
3. A small simulation (your own script) comparing your rule to a flat price.
4. `NOTES.md`: assumptions about rider behaviour, and fairness concerns of surge.

### Stretch goals

- Smooth the multiplier over time so it does not flicker.
- Per-zone pricing with neighbour spill-over.
- Show a case where your rule is wrong.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Monotonic, bounded, no division by zero |
| Modelling | Stated assumptions, simulation that tests them |
| Tests | Boundary cases and monotonicity |
| Judgment | Notes address rider trust and regulation |

### Time box

Four hours.

### How to submit to yourself

```
cd companies/lyft/starter
make test
STRETCH=1 make test
```

## How to stand out

1. State your demand model before coding it.
2. Make the simulation reproducible with a seed.
3. Test monotonicity, not just examples.
4. Discuss who is harmed by surge and how a cap or smoothing helps.
5. Keep the pricing function pure so it is trivial to test.
6. Report real timing; one report says the task ran far over its advertised length.
7. Ask your recruiter what is expected before starting; one reviewer felt the target was very specific.

## What candidates report

Lyft take-home reports are mixed and thin. The one readable current guide lists a 90-minute laptop programming test on the
onsite and no take-home, so the format likely depends on team and year. Treat everything below as anecdote.

| | |
|---|---|
| Roles | Software engineer, data science, data engineering |
| Stack | Unknown for SWE; a ride-sharing dataset for data science |
| Time box | 6 hours in one report; "longer than advertised" in another; both undated here |
| Deliverable | Code or analysis; data science candidates present at the onsite |
| How it is graded | Unknown; one reviewer felt it expected something very specific |

The Aced guide (formerly Exponent; no publication date, a 2026 page) lists a recruiter screen, a one-hour technical phone
screen on CoderPad, then four onsite rounds: system design (60 minutes), coding fundamentals, a 90-minute laptop
programming test with internet access and a language of your choice, and a behavioural round. It does not mention a
take-home. The Glassdoor reports of a timed take-home emailed back after live coding, and of a transportation-optimisation
challenge, come from search snippets of reviews whose dates we could not confirm.

### Sources

- [Glassdoor: Lyft interview reviews](https://www.glassdoor.com/Interview/Lyft-Interview-Questions-E700614.htm), read 2026-12-13 (seen via search, individual reviews not opened, no review IDs cited; review dates unconfirmed): a timed take-home of about 6 hours emailed back after live coding, a complaint that the task expected something very specific, and a transportation-optimisation challenge
- [Aced (formerly Exponent): Lyft software engineer interview guide](https://www.aced.io/guides/lyft-software-engineer-interview), read 2026-12-13 (page loaded; no publication date shown, 2026 guide): four onsite rounds including a 90-minute laptop programming test; no take-home listed
- [Medium: Lyft data science interview questions (Acing AI)](https://medium.com/acing-ai/lyft-data-science-interview-questions-463f2d5bdea4), read 2026-12-13 (page returned 403 when fetched, so we know it only from a search snippet; undated): a ride-sharing dataset task and a presentation

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/lyft-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

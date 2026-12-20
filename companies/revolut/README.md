---
company: Revolut
slug: revolut
reported_format: "Take-home after a recruiter screen (2019-2020 reports: banking or money-transfer API, load balancer; a more recent review mentions a CRUD home coding task), then system design and team interviews"
time_box: "deadline reported as 3 to 7 days; hours of work unknown"
last_reviewed: 2026-12-13
---

# Revolut take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/revolut](https://thita.ai/take-home-assignments/revolut?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/cases.py` tracks cases through `submitted`, `in_review`, `approved`, `rejected` and `needs_info`. A reviewer may
hold at most two cases in review. Only the assigned reviewer can decide a case, and `approved` and `rejected` are final.
Make it safe to use from a real API: a client that retries a decision after a timeout must not get an error or apply it
twice, and assigning a group of cases must succeed or fail together.

### Requirements

1. Keep the baseline tests green.
2. Add idempotency: `decide(..., key=k)` seen before returns without changing anything; the same key with a different
   decision is an error; a new key on an already decided case is still an error.
3. Implement `batch_assign(requests)` as all-or-nothing, counting the reviewer cap across the whole batch.
4. `NOTES.md`: the invariants you protect, and what changes with concurrent callers.

### Stretch goals

- A `reopen(case_id, supervisor)` that moves a rejected case back to `submitted`, with a log entry saying who did it.
- Recompute every case's state from the log alone, and test that it matches.
- A thin function layer that maps errors to HTTP status codes.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | A case has a reviewer exactly when it is in review, and no reviewer exceeds the cap, after every operation, failed or not |
| Design | Validation, transition rules and storage separated |
| Tests | Failure paths leave state and log unchanged |
| Notes | Concurrency and idempotency discussed honestly |

### Time box

Five hours. Reports suggest candidates overspend; the notes matter more than extra features.

### How to submit to yourself

```
cd companies/revolut/starter
make test                 # baseline; stretch tests are skipped
make check                # compile plus baseline
STRETCH=1 make test       # requirement 2 and 3 tests; fails until you build them
```

The shipped stretch tests cover requirements 2 and 3; the stretch goals above have no shipped test.

## How to stand out

1. Make illegal states unrepresentable, or test that they are unreachable, and say which you chose. Reviewers of money-flavoured tasks probe invariants first.
2. Treat idempotency as a first-class requirement, since API calls are retried.
3. Write down the invariants and test them after every operation.
4. Ask clarifying questions early. One report says requirements changed or were abstract.
5. Keep a short README with run instructions; reviewers may skim the work shortly before the onsite.
6. Prepare to defend the design in a system-design conversation afterwards, including how you would find slow queries.
7. State clearly what you did not build and why.

## What candidates report

Many reviewers across years describe a home test between the recruiter call and the onsite. The best-described report is
from September 2019 and the others are mostly undated to us, so the format may have changed. Topics vary, but money
movement and service design recur. Revolut is reported to have replied on Glassdoor that some older home tests were
time-consuming. We found no Revolut page describing the current process.

| | |
|---|---|
| Roles | Backend engineer (London, September 2019) and other engineering roles in Glassdoor reviews |
| Stack | Candidate's choice in several reports; Spring Boot, Python and Java are mentioned |
| Time box | A 3-day or 7-day window to return it; no stated working hours |
| Deliverable | A service plus tests: a banking API, money-transfer REST API, load balancer or high-availability service; a more recent review mentions implementing CRUD |
| How it is graded | Unknown. One candidate says the interviewer reviewed it only briefly before the onsite; another says requirements changed during a load balancer task |

Reviewers disagree on difficulty: one called a banking API easy and straightforward with seven days to return it, others
called assignments vague, a big time sink, or too long. Questions after the take-home reportedly included how to tell
whether database queries are slow, and a later round covered transactions and CAP theorem. The process reported most often:
screening call, take-home, onsite system design, then team interviews. Most outcomes in the reviews we saw are negative or
no-offer, which fits the way unhappy people post more.

### Sources

- [LeetCode discuss: Revolut backend engineer, London, Sep 2019 (reject)](https://leetcode.com/discuss/interview-experience/651695/revolut-backend-engineer-london-sep-2019-reject), read 2026-12-13 (page returned 403 when fetched, so snippet only; dated Sep 2019 by its title): stage order (screen, take-home, onsite system design, team interviews) and a banking API task
- [Glassdoor: Revolut interview reviews](https://www.glassdoor.com/Interview/Revolut-Interview-Questions-E1176471.htm), read 2026-12-13 (seen via search, review pages not opened, no review IDs cited; individual dates mostly unconfirmed, ranging 2019 to 2026 per the snippets): money-transfer REST API and load balancer tasks, 3-7 day windows, changing requirements, and Revolut's reply that some older home tests were time-consuming

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/revolut-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Dunzo
slug: dunzo
reported_format: "Take-home low-level design (machine coding) task after an online test, with deadlines of one to two days; reports are from 2021 to 2023"
time_box: "one day to a weekend reported; one task estimated at about 3 hours but expected back in two days"
last_reviewed: 2026-12-13
---

# Dunzo take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/dunzo](https://thita.ai/take-home-assignments/dunzo?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an order batching module for a courier service. Given pending orders with pickup and drop points and couriers with a bag capacity, group nearby orders into batches so that a courier picks up several before dropping, while respecting capacity and a maximum detour.

### Requirements

1. Batches never exceed capacity.
2. A batch's total route length (pickup-all then drop-all in the order you choose) must not exceed the sum of individual trips plus the allowed detour.
3. Deterministic output for the same input.
4. Tests and `NOTES.md` on the heuristic and its failure cases.

### Stretch goals

- Compare your heuristic with brute force on small inputs.
- Time windows: an order must be delivered by a deadline.
- Re-batch when a new order arrives mid-route.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Constraints hold on random inputs |
| Design | Heuristic isolated from constraint checks |
| Tests | Capacity and detour boundaries |
| Notes | Honest about where the heuristic loses |

### Time box

Three hours, matching the 3-hour estimate one reviewer mentions.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Treat the deadline as real: reviewers describe two days, or one.
2. Read the requirements document twice and write assumptions down.
3. Get a working version early; one report mentions a rejection before submitting.
4. Keep design clean: classes with one job each.
5. Test constraint boundaries explicitly.
6. Prepare for algorithm rounds in parallel, since reports pair them with the assignment.
7. Be ready on Linux and networking basics if the role is backend infrastructure.

## What candidates report

Dunzo reports, mostly from 2021 to 2023, describe a take-home that candidates found rushed. We could not find anything from Dunzo, and the reports are more than three years old, so check the current process with your recruiter.

| | |
|---|---|
| Roles | Backend software engineer (SE 2 and SDE II), interns |
| Stack | Candidate's choice in the reports we saw |
| Time box | About two days over a weekend; one day in another report; a 3-hour estimate with a two-day deadline |
| Deliverable | Working code for a low-level design problem with requirements in a document |
| How it is graded | Unknown |

A GeeksforGeeks write-up (last updated 29 July 2021) says that after a HackerRank round the candidate got a machine-coding
assignment: the low-level design of a coffee machine with ingredient storage, where a drink cannot be made once an
ingredient runs out. A LeetCode post titled "Dunzo SE 2 Backend Bangalore" is described in search results as a low-level
design take-home with requirements in a PDF and about two days to return working code (the page did not load for us;
undated). A Glassdoor reviewer (SDE II, seen via search, 2021) says the task was estimated at about three hours but due in
two days, and that an algorithms round was scheduled before submission. Other reports describe a HackerRank test followed by
algorithm rounds and, in 2022, system topics such as Linux, networking and Kubernetes scenarios.

### Sources

- [GeeksforGeeks: Dunzo interview experience 2021, 4+ years](https://www.geeksforgeeks.org/?p=652667), read 2026-12-13, page last updated 29 Jul 2021: HackerRank round, then a coffee-machine low-level design machine-coding assignment
- [LeetCode discuss: Dunzo SE 2 Backend Bangalore](https://leetcode.com/discuss/interview-experience/1393307/dunzo-se-2-backend-banglore), read 2026-12-13 (page did not load; claim taken from a search result; undated): low-level design take-home with a PDF of requirements
- [Glassdoor interview reviews for Dunzo, SDE II, seen via search, 2021](https://www.glassdoor.com/Interview/Dunzo-Interview-Questions-E1616162.htm), read 2026-12-13 (listing page; the individual review was not opened): deadline longer than the estimate and rejection timing
- [LeetCode discuss: Dunzo SE 2 Backend](https://leetcode.com/discuss/interview-experience/1240760/dunzo-se-2-backend), read 2026-12-13 (page did not load; search result only; undated): process order for a backend candidate

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/dunzo-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

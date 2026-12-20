---
company: Delhivery
slug: delhivery
reported_format: "No take-home found; reports describe an online DSA assessment (45 to 120 minutes) then technical rounds with logistics scenarios and design"
time_box: "45 to 120 minutes for the online coding test (varies by year)"
last_reviewed: 2026-12-13
---

# Delhivery take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/delhivery](https://thita.ai/take-home-assignments/delhivery?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a routing helper for a delivery hub. Given a list of parcels with `(id, pincode, weight_kg, deadline_hour)` and riders with a capacity in kg, assign parcels to riders so that no rider exceeds capacity and the number of parcels delivered before their deadlines is maximised using a greedy rule you can defend. Any language, about three hours.

### Requirements

1. `assign(parcels, riders)` returns a mapping rider to parcel ids in delivery order and a list of unassigned parcels with reasons.
2. Parcels are delivered earliest deadline first within a rider; a rider's capacity is total weight, not count.
3. Explain in notes why your greedy rule is not optimal in general and give a counterexample you found.
4. Group by pincode where possible: a rider should prefer parcels from the same pincode when deadlines allow, as a stated tie-break.
5. Tests for empty inputs, a parcel heavier than any rider, equal deadlines and exact capacity.

### Stretch goals

- Compute the true optimum by brute force for up to 8 parcels and compare with your greedy rule on random data.
- Add a time per parcel and check deadlines properly.
- Handle riders starting at different hours.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Capacity respected, deterministic output |
| Design | Greedy rule isolated and replaceable |
| Tests | Edge cases and a brute-force comparison |
| Communication | A real counterexample to your own heuristic |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- a parcel heavier than the largest rider capacity is unassigned with the reason named;
- exact capacity fits, one kilogram more does not;
- equal deadlines resolve by id so output is stable;
- the brute-force comparison runs on 200 random small cases and you record where greedy loses.

## How to stand out

1. Practise the reported DSA staples: dynamic programming, knapsack, palindromes, tree path sums and cache design with recency and frequency.
2. Write complete runnable code in live rounds. One candidate says logic alone was not accepted.
3. Prepare logistics-flavoured examples: routing, scheduling and assignment, which reports mention.
4. Know the test platform's time limit before you start; reports range from 45 to 120 minutes.
5. For SDE-1 and above, prepare system design with a real-time tracking or dispatch example.
6. Be honest about heuristics: say when your approach is greedy and not optimal, as it separates you from candidates who overclaim.
7. Prepare a clear answer on motivation for the managerial round.

## What candidates report

We found no take-home for Delhivery. Candidates describe an online coding test, technical interviews that include logistics-flavoured problems and, from SDE-1 level up, system design. The practice set is generic.

| | |
|---|---|
| Roles | SDE and software developer reports, campus and off-campus |
| Stack | Language of your choice on the test platform |
| Time box | 60 minutes (2019), 45 minutes (2021), 120 minutes (2020 and others) |
| Deliverable | Auto-graded coding answers, then live code on a call |
| How it is graded | Test cases online; interviewers sometimes want full code, not just logic |

**What is reported.** A August 2025 Glassdoor review lists an online assessment on arrays, strings and dynamic programming followed by technical rounds covering data structures and logistics scenarios. Earlier posts describe a 60-minute test with two problems (2019), a 45-minute round (2021) and a 120-minute medium-level round (2020). Reported problems include longest palindromic substring, 0-1 knapsack, duplicates in an array, a tree path sum and an LRU-style cache tracking recency and frequency. One 2023 candidate was told that explaining the logic was not enough: they wanted full code.

**Also reported.** System design questions at SDE-1 and above, and HR or managerial rounds about motivation.

### Sources

- [Glassdoor interview reviews for Delhivery](https://www.glassdoor.co.in/Interview/Delhivery-Interview-E7412511.htm), seen via search snippets 2026-12-13, individual reviews undated: August 2025 process description
- [Delhivery interview experience, May 2025 (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/delhivery/interview-experience-by-khushmn-sangha-off-campus-may-2025), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): off-campus rounds
- [Delhivery on-campus experience, June 2023 (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/delhivery/interview-experience-by-guneet-malhotra-on-campus-jun-2023), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): full code expected

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/delhivery-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Microsoft
slug: microsoft
reported_format: "No project take-home found; reports describe recruiter-sent HackerRank-style online assessments with 2 problems"
time_box: "65 to 70 minutes for 2 problems in two reports; one report mentions about 10 days to start"
last_reviewed: 2026-12-13
---

# Microsoft take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/microsoft](https://thita.ai/take-home-assignments/microsoft?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Implement `merge_intervals(intervals)`, which merges overlapping or touching closed intervals given in any order, and `top_k_words(words, k)`, which returns the `k` most frequent words, ordered by count (highest first) and then alphabetically. Write both from scratch, with tests, in a combined time of 70 minutes.

### Requirements

1. `merge_intervals` runs in O(n log n), does not mutate its input, and merges `[1, 2]` and `[2, 3]` into `[1, 3]`.
2. `top_k_words` runs in O(n log k) using a heap, with the tie rule above.
3. Tests for empty input, a single interval, nested intervals, `k` larger than the number of distinct words, and ties.
4. A paragraph of notes on how you would change `top_k_words` if the words arrived as a stream too large for memory.

### Stretch goals

- `min_rooms(intervals)`: the largest number of intervals open at the same instant, by sweeping over start and end events.
- Half-open intervals as an option, with the touching rule changed and tested.
- A randomised test comparing each function with a slow but obviously correct version.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Passes edge cases, not just samples |
| Complexity | Meets the stated bounds |
| Tests | Randomised comparison with a naive version |
| Communication | Notes on streaming and limits |

### Time box

Seventy minutes, to match the reported shape (65 to 70 minutes for two problems).

### How to submit to yourself

Set a timer, stop at seventy minutes, and then spend extra time reviewing what you would have fixed.

## How to stand out

1. Practise two problems in about an hour, one medium and one hard.
2. Write a naive solution first and compare against it with random tests.
3. Know the classic structures well: hash maps with linked lists (LRU caches), sliding windows, heaps, sort-and-sweep.
4. Read problem constraints before choosing an approach.
5. Keep code readable; later interviews often revisit your style.
6. Confirm the platform and the start window in your invitation.
7. Different teams interview differently, so ask for the format.

## What candidates report

The Microsoft reports we found describe a take-home-style online assessment: a link from a recruiter, a window to begin, and two coding problems. We found no project take-home. Microsoft is a very large company and teams differ, so treat this as a thin picture. Confidence is low: the assessment reports are search snippets from Glassdoor that we could not open, they are undated or from 2023, and the one readable page we found (an Aced/Exponent loop write-up) does not mention an online assessment at all.

| | |
|---|---|
| Roles | Software engineer, including interns and new graduates |
| Stack | Language of your choice on the assessment platform |
| Time box | 2 questions in 65 minutes in one report, 2 in 70 minutes in a 2023 report; one report mentions about 10 days to start |
| Deliverable | Two coding problems, one easy-to-medium and one hard in one account |
| How it is graded | Unknown |

Problems mentioned include a sliding-window hard problem and an LRU cache. A Glassdoor question page titled around a take-home technical test exists; we saw only its snippet. The readable Aced/Exponent write-up describes a phone coding round and a same-day final loop for an entry-level US candidate; it mentions no online assessment and no take-home.

### Sources

- [Microsoft software engineer interview experience (Aced, formerly Exponent)](https://www.aced.io/experiences/microsoft-software-engineer-interview-5c40e3), read 2026-12-13, undated (the interview was about 9 months before the page was captured, entry-level L3, US): phone coding round plus a final loop of four back-to-back rounds; no online assessment or take-home mentioned
- [Glassdoor interview reviews for Microsoft (listing)](https://www.glassdoor.com/Interview/Microsoft-Interview-Questions-E1651.htm), read 2026-12-13 (not opened; reviews seen only as search snippets, undated except one 2023 report): recruiter-sent HackerRank-style assessments with 2 problems in 65 to 70 minutes, one report of about 10 days to start

Also seen via search and not opened, so no link: a Glassdoor question page about a "take-home technical test" at Microsoft (undated).

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/microsoft-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

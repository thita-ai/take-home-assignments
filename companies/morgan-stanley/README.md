---
company: Morgan Stanley
slug: morgan-stanley
reported_format: "Mostly online assessments and technical rounds; one candidate describes a first-round coding challenge done at home"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Morgan Stanley take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/morgan-stanley](https://thita.ai/take-home-assignments/morgan-stanley?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small limit order book. Orders are buy or sell with a price and quantity. A new order matches against the best opposite orders, with price-time priority, and any unmatched remainder rests in the book.

### Requirements

1. Match at the resting order's price; partial fills allowed.
2. Earlier orders at the same price fill first.
3. Cancel by order id, and report fills as a list of trades.
4. Tests including empty book, exact fill, partial fill and multi-level sweep, plus `NOTES.md` on complexity.

### Stretch goals

- Market orders and immediate-or-cancel orders.
- A snapshot of the top five price levels per side.
- Replay a file of orders and print the resulting trades deterministically.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Price-time priority and quantities always add up |
| Design | Book structure chosen and justified |
| Tests | Fills, partial fills and cancels |
| Notes | Complexity per operation |

### Time box

Four hours.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Say the matching rule in one sentence before coding.
2. Use integer prices and quantities.
3. Test the sweep through several price levels, the usual bug site.
4. Choose a structure (heaps, sorted lists, queues per level) and state the cost of cancel.
5. Brush up on Java and SQL if your role mentions them; the one at-home report was followed by questions on both.
6. Practise the timed formats reported: online assessment with DP and LRU cache.
7. Ask the recruiter which stage format applies.

## What candidates report

Morgan Stanley reports are mostly online assessments, technical phone interviews and personal interviews. We found one report of an at-home coding challenge, so we treat a take-home as possible but not standard.

| | |
|---|---|
| Roles | Software engineer / analyst (office and level unknown) |
| Stack | Java and SQL questions in the one report with an at-home challenge |
| Time box | Unknown |
| Deliverable | Coding challenge completed at home, then a phone interview with a coding question |
| How it is graded | Unknown |

All reports are undated in what we could see. Other reviews describe an online assessment followed by an interview, with dynamic programming and LRU cache questions, and a three-round process of aptitude, technical and interview. Sample questions named include finding the last occurrence of a target in a sorted array and designing a parking lot.

### Sources

- [Glassdoor interview reviews for Morgan Stanley, software engineer, seen via search, December 2026](https://www.glassdoor.com/Interview/Morgan-Stanley-Interview-Questions-E2282.htm), read 2026-12-13 (listing page; we could not open reviews and the review dates were not visible): a first-round coding challenge at home then a Java and SQL phone interview; an online assessment then an interview (dynamic programming, LRU cache); an aptitude, technical and interview process
- [Medium: Morgan Stanley interview experience (opengig)](https://medium.com/@opengig/morgan-stanley-interview-experience-a7db3b12874c), read 2026-12-13 (undated; the page returned HTTP 403, so a search snippet only): a campus candidate's account of the rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/morgan-stanley-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: BlackRock
slug: blackrock
reported_format: "Timed HackerRank challenge (about 90 minutes to 3 hours, three questions) as the common first step; no long take-home found"
time_box: "90 minutes (2019), 2 days to return (2020), 3 hours (2025), varying by report"
last_reviewed: 2026-12-13
---

# BlackRock take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/blackrock](https://thita.ai/take-home-assignments/blackrock?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Practise a 120-minute set with four parts. (1) Return the longest run of consecutive days with positive returns from a list of daily returns. (2) A SQL part: given tables `trades(id, account, symbol, qty, price)` and `accounts(id, region)`, write queries for notional per region and the top symbol per account. (3) Recursion: total market value of nested portfolios, where a portfolio holds positions and sub-portfolios. (4) A small object-oriented design: a `Position`, `Portfolio` and `RiskRule` interface where rules can be added without editing the portfolio.

### Requirements

1. Solve all four in your language of choice and SQL dialect of choice, with your own test data.
2. Parts 1 and 3 must handle empty inputs and deep nesting without recursion errors for depth 1000 (use iteration if needed).
3. Part 2: write the queries and a script that creates the tables and checks your answers on a seed dataset.
4. Part 4: demonstrate adding a new rule without editing `Portfolio`.
5. Notes: time spent per part and the first thing you would fix.

### Stretch goals

- Do part 2 with window functions and without them, and compare.
- Add a randomised test for part 1.
- Make part 3 work on a cyclic structure by detecting the cycle.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | All four parts pass your seed data |
| Breadth | SQL, recursion and design handled competently |
| Time | Done within the box with honest notes |
| Design | Part 4 extends without modification of existing code |

### Time box

Two hours, then fifteen minutes of notes.

### How to submit to yourself

There is no starter, since the reported test is platform-based and mixes skills. Use SQLite for part 2. Self-check list:

- all-negative returns give a run length of 0;
- an account with no trades appears or does not appear in your query, as you decided and stated;
- a portfolio nested 1000 levels deep returns the right total;
- a new rule class is added in a separate file and used by the portfolio.

## How to stand out

1. Ask which platform and format you have: HackerRank, HireVue or CodeSignal-like. Reports include all of them across years.
2. Practise SQL, not only algorithms. A report mentions five SQL questions in one assessment.
3. Be ready for a JavaScript or Java question even if you applied for another stack; one report mixes them.
4. Brush up on object-oriented design basics; one candidate recalls a design question.
5. For HireVue, practise recorded answers: two minutes, one example, a clear structure.
6. Keep a time budget per question; with three questions in 90 minutes you have thirty each.
7. Check edge cases before submitting: empty, one element, duplicates, large input.

## What candidates report

Candidates describe a HackerRank challenge as BlackRock's common first technical step, sometimes done over a weekend or within two days, and in 2025 a HireVue assessment for internships. We found no official page and no multi-day project.

| | |
|---|---|
| Roles | Software engineer, application engineer and intern reports |
| Stack | Java, JavaScript, SQL and algorithms appear in different reports |
| Time box | 90 minutes (2019 report), two days to clear it (2020), three hours (2025 report), a weekend (one New York report) |
| Deliverable | Auto-graded answers to three questions, sometimes with SQL and JavaScript |
| How it is graded | Test cases on the platform; one report mentions an object-oriented design question |

**What recurs.** A HackerRank test with about three questions on arrays, strings, recursion and algorithms, rated easy to medium, followed by interviews or an onsite.

**What is one report.** A 2019 New York candidate had a 90-minute test then an onsite. A 2020 Java candidate had two days and three questions, two on data structures and one on JavaScript. One candidate saw two simple JavaScript questions, five SQL questions and one Java question. A 2025 intern had a HireVue assessment with two coding tests and a recorded video answer. One 2025 report calls the HackerRank a three-hour problem-solving test. An aggregator quotes a pass rate for New York; we do not repeat it because it is not corroborated.

### Sources

- [Glassdoor interview listing for BlackRock, Glassdoor](https://www.glassdoor.com/Interview/BlackRock-Interview-E9331.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): HackerRank format reports; more recent assessment details
- [LeetCode Discuss posts for BlackRock](https://leetcode.com/discuss/interview-experience?query=BlackRock), seen via search snippets 2026-12-13, specific post not re-confirmed (dated 2019; listing page linked, not the post): 90-minute test then onsite (post: BlackRock SWE NYC Oct 2019 (LeetCode discuss))

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/blackrock-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

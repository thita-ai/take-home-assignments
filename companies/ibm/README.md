---
company: IBM
slug: ibm
reported_format: "Timed online coding assessment (HackerRank) with two or three problems, sometimes plus multiple-choice questions; not a long take-home in most reports"
time_box: "About 75 minutes in one review; others recall one hour or 45 minutes; one mentions three questions"
last_reviewed: 2026-12-13
---

# IBM coding assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/ibm](https://thita.ai/take-home-assignments/ibm?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/problems.py` has three functions that are correct but naive: first unique character, count of index pairs that sum to a
target, and top customers by total. Keep them correct and make the slow ones fast.

### Requirements

1. All baseline tests keep passing.
2. Write the complexity of each function (time and space) in `NOTES.md`, before and after.
3. Add tests for empty input, a single element and duplicates.

### Stretch goals

- `pair_count` does linear work (the test counts executed lines on 3,000 numbers, not seconds; `STRETCH=1 make test`).
- `first_unique_char` does not call `s.count` once per character.
- Write the equivalent of `top_customers` as one SQL query against an `orders(customer, amount)` table, and say how you would index it.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Every edge case handled; results unchanged from the naive version |
| Design | Hash maps and counters used for the reason you state |
| Tests | Edge cases written before the optimisation |
| Communication | Complexity noted for each change |

### Time box

75 minutes, one sitting, no editor help beyond what the platform gives you. Then spend 15 minutes on the notes.

### How to submit to yourself

```
cd companies/ibm/starter
make test
STRETCH=1 make test    # fails until the naive loops are replaced
```

## How to stand out

1. Read all problems first and start with the one you can finish fastest; a timed score counts passed cases.
2. Pass the sample cases, then think of three edge cases of your own before submitting.
3. Name the language you are strongest in and use it; reports say any language is accepted.
4. Practise arrays, hash maps and a basic SQL aggregate; they appear in the reports.
5. If multiple-choice questions exist, do not skip them; one report says they are required to proceed.
6. Prepare to discuss your code live afterwards: data structures, object-oriented ideas and one project.
7. Keep your behavioural stories ready; reports mention structured behavioural questions in later rounds.

## What candidates report

Most IBM candidates describe a timed online coding assessment on HackerRank, not a multi-day take-home. The reports are anonymous
and vary by role and location, and we found no official IBM description.

| | |
|---|---|
| Roles | Entry-level software and AI engineer roles, interns and experienced developers (Glassdoor) |
| Stack | Any language on the platform in one report; another mentions Java syntax questions for an internship, and one mentions an SQL question |
| Time box | About 75 minutes for two questions (one review); one hour or 45 minutes in others; three questions in another |
| Deliverable | Code that passes hidden test cases; one report adds five multiple-choice questions and says all must pass |
| How it is graded | Automated test cases; one report says you must pass them all to proceed |

**What recurs.** Arrays and hash maps, easy-to-medium problems, a platform where you can run code against sample cases. After the test some
candidates are invited to a live technical interview on the same platform, covering data structures, object-oriented ideas, project
experience and behavioural questions.

**What is a single report.** One reviewer says you must finish one HackerRank before applying to another IBM job and starting a second assessment.
One says the test is fine if you know a popular list of 75 problems.

### Sources

- [Glassdoor interview listing for IBM, Glassdoor](https://www.glassdoor.com/Interview/IBM-Interview-Questions-E354.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): HackerRank, usually two questions, 45 to 75 minutes, one SQL question in an intern assessment (software roles; the listing returned HTTP 403 to our fetcher, so claims come from search-result snippets of reviews dated roughly 2025 to March 2026; no review-specific page was opened); process and assessment (entry software engineer; reviews dated about Sep 2025); process and assessment (entry AI engineer)

IBM publishes no description of this assessment that we could find. All sources are anonymous and unverified.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/ibm-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

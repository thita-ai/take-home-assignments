---
company: eBay
slug: ebay
reported_format: "Mostly a timed CodeSignal-style online assessment; a few reports describe a longer coding exercise (one says a 3-hour session) discussed in a later technical interview"
time_box: "About 60 minutes for the online assessment in one report; about 3 hours for the longer exercise in another; 70 to 90 minutes in other role-specific reports"
last_reviewed: 2026-12-13
---

# eBay take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/ebay](https://thita.ai/take-home-assignments/ebay?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Implement an in-memory auction engine. An auction has an item id, a starting price in cents, a minimum bid increment in cents and an end time. Bidders place a
maximum amount they are willing to pay (a proxy bid). The visible price is the lowest amount that beats the second-highest maximum by one increment, never above the winner's own maximum.

### Requirements

1. `place_bid(auction, bidder, max_cents, at)` accepts or rejects a bid. Reject bids below the current price plus one increment, bids after the end time and bids from the current leader that do not raise their own maximum.
2. `current_price(auction)` and `leader(auction)` reflect proxy-bidding rules.
3. Ties on maximum go to the earlier bid.
4. `close(auction, now)` returns the winner and final price, or no winner if the reserve of the starting price was never met.
5. Unit tests for a three-bidder sequence you can verify by hand, a tie, a late bid and an equal-maximum bid.

### Stretch goals

- A reserve price that is hidden but enforced at close.
- A last-minute extension rule: a bid in the final minute extends the end by a minute.
- A bid history that shows only the visible price changes.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Price rule right at ties and at the maximum |
| Explanation | You can narrate a three-bidder example step by step |
| Complexity | A sensible structure for bids; you can say its cost |
| Tests | Hand-verified sequences, not just random ones |
| Clarity | Small functions and honest names |

### Time box

Three hours. Spend the first twenty minutes writing the three-bidder example on paper.

### How to submit to yourself

Explain your solution to a friend in five minutes without reading the code. If you stumble on the price rule, simplify the code until you can say it clearly.

## How to stand out

1. Expect a conversation about your solution; practise explaining it in a minute and then in five.
2. Write the worked example in the README so a reviewer can check the logic without running anything.
3. State the complexity of each operation, and what you would change at ten times the volume.
4. If the platform scores speed, handle the easy problems quickly and leave time for the hard ones; do not sink an hour into one.
5. Practise array, two-dimensional array and graph problems, since reviewers name them.
6. Handle edge cases the prompt does not mention: empty input, ties, a single element.
7. Ask your recruiter which format applies before you prepare for the wrong one.

## What candidates report

The reports we found for eBay are mostly timed online assessments, not multi-day projects. A few describe a longer exercise that is then discussed with an engineer.
We found no official description. Treat the details as anecdotes from anonymous reviews, mostly undated in the snippets we saw.

| | |
|---|---|
| Roles | Software engineer (several), some internship reports |
| Stack | Language of your choice on the assessment platform in the reports we saw; not stated for the longer exercise |
| Time box | One report: a CodeSignal test of about 60 minutes with 4 problems. Another: a 3-hour coding session with an assignment |
| Deliverable | Working solutions to timed problems; for the longer exercise, a solution discussed afterwards |
| How it is graded | One reviewer says the platform also scores speed: finishing faster earns more points |

**What recurs.** A coding challenge sent after an HR call, then a technical interview, sometimes about that very challenge. Topics named include arrays, two-dimensional arrays and graphs.

**What is a single report.** The 3-hour session and the claim that the last two of four problems are hard are each one reviewer. Difficulty ratings range from "not hard" to "medium to hard".

**What we could not find.** A take-home that runs for days. If your recruiter describes one, ask for the time expectation and whether you may use libraries.

### Sources

- [Glassdoor interview reviews for eBay](https://www.glassdoor.com/Interview/eBay-Interview-Questions-E7853.htm), read 2026-12-13 via search only (the page did not load for our fetcher; snippets undated): reviews describing a CodeSignal-style assessment of about 60 minutes with four problems, a coding challenge after an HR call followed by a technical interview about it, a three-hour coding session with an assignment, and topics including arrays and graphs. Speed-based scoring is one reviewer's claim.
- [Naukri Code360: eBay senior software engineer interview experience](https://www.naukri.com/code360/interview-experiences/ebay/interview-experience-by-kanhaiyalal-patel-senior-software-engineer-dec-2025-exp-0-2-years), December 2025, seen via search (snippet only), read 2026-12-13: a 90-minute online coding round for a senior role. A search also surfaced a recent-graduate report of four LeetCode-style questions in 70 minutes, so length varies by role.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/ebay-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

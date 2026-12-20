---
company: Robinhood
slug: robinhood
reported_format: "A multi-day take-home reported for at least two roles (a 1 to 3 page written response in one report, a presentation-style deliverable in another), plus, for software engineers, an online assessment and a design round (platform not confirmed)"
time_box: "One report: a two-week window to start, 24 hours once opened. Another: several days. Hours of effort are not stated"
last_reviewed: 2026-12-13
---

# Robinhood take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/robinhood](https://thita.ai/take-home-assignments/robinhood?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a portfolio ledger. Events arrive as a list of trades (buy or sell, symbol, quantity, price per share in cents, timestamp) and corporate actions (a stock split with a ratio). Quantities may be fractional with up to six decimal places. Compute positions and realised gain using first-in-first-out lots.

### Requirements

1. Represent quantities exactly (no binary floats); a decimal or integer micro-share unit is fine.
2. `positions(events)` returns shares held and total cost basis per symbol.
3. `realised(events)` returns realised gain or loss per symbol using FIFO lot matching, including partial lot sales.
4. A sale larger than the shares held raises an error that names the event.
5. A split multiplies share counts and divides the per-share cost so total cost basis is unchanged.
6. Tests: a partial sale across two lots, a split between buy and sell, a fractional quantity and an oversell.

### Stretch goals

- Support lot selection by highest cost as an alternative rule, without editing the FIFO code.
- Produce an end-of-day valuation from a price table, flagging missing prices.
- Write a short one-page note on what would change if events arrived out of order.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Exact arithmetic; basis preserved across splits |
| Domain modelling | Lots, trades and actions are named types |
| Error handling | Oversell and bad input fail with specifics |
| Tests | Partial lots and splits are covered |
| Writing | The note is clear and short |

### Time box

Four to five hours, or two days of evenings. Include the one-page note in that time.

### How to submit to yourself

Compute one scenario by hand on paper before you write any code, then use it as your first test.

## How to stand out

1. If the take-home is a written response, answer the question that was asked, structure it with a recommendation first, and keep to the page limit.
2. If it is a presentation, rehearse it; reviewers describe work that needs several days, and the delivery is part of the result.
3. Treat money and quantities exactly. Never use floats for balances.
4. Name assumptions in writing: lot rules, rounding, how you treat a missing price.
5. For software engineering, prepare a timed coding test (the report we read asked for an LRU cache) and a system design round (it asked for a distributed job scheduler).
6. Discuss failure modes honestly: out-of-order events, duplicated events, partial fills.
7. Ask the recruiter what the deliverable is and what the review looks like, because reports differ by role.

## What candidates report

Robinhood is the retail brokerage. Anonymous reviews describe a take-home as part of the process for some roles. For software engineers the one report we read in full describes an online assessment (an LRU cache) and a distributed job-scheduler design round. We found no official description.

| | |
|---|---|
| Roles | Software engineer (online assessment, system design); other roles for the written and presentation take-homes (the snippets did not always say) |
| Stack | Not stated |
| Time box | A two-week window to begin and 24 hours to finish once opened (one report); several days (another) |
| Deliverable | A 1 to 3 page written response to an open-ended prompt (one report); a presentation-style file (another) |
| How it is graded | Not stated. Reviewers call it fair but a substantial amount of work |

**What recurs.** Reviewers who got a take-home describe it as longer-form work rather than a quick coding test. One calls it better than 48-hour take-homes elsewhere.

**What is a single report.** The written response format, the 24-hour clock and the Seattle rejection with no feedback each come from one review. The design round in the one software engineer report we read was a distributed job scheduler.

**What we could not find.** A software-engineering take-home that is a coding project. The one engineer report we read in full has an online assessment, not a project.

### Sources

- [Glassdoor interview reviews for Robinhood](https://www.glassdoor.com/Interview/Robinhood-Interview-Questions-E1167765.htm), seen via search 2026-12-13 (the page did not load for our fetcher; snippets undated): take-home reports, namely a hosted assignment with a two-week start window and 24 hours once opened, a presentation-style file over several days, and a rejection with no feedback after a take-home.
- [aced.io (formerly Exponent): Robinhood software engineer interview](https://www.aced.io/experiences/robinhood-software-engineer-interview-03c8b5), read in full 2026-12-13, no absolute date given ("interview 2 years ago, submitted 4 months ago" when read): four stages (online assessment with an LRU cache question, recruiter screen, a technical interview on whether to introduce fractional share trading, a final round designing a distributed job scheduler); offer; rated very easy. CodeSignal is not mentioned on the page.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/robinhood-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

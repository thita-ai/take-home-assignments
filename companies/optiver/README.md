---
company: Optiver
slug: optiver
reported_format: "Online assessment on HackerRank-style platform reported, not a classic project take-home"
time_box: "about 75 minutes to 2 hours depending on the report; one report describes a 2-day window"
last_reviewed: 2026-12-13
---

# Optiver take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/optiver](https://thita.ai/take-home-assignments/optiver?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/book.py` is a limit order book with price-time priority. `submit` matches an incoming order against resting ones and rests the remainder. The baseline handles limit orders. Exchanges also need cancels, immediate-or-cancel orders and a book that stays fast under load.

### Requirements

1. Trades execute at the resting order's price.
2. Within a price, the earlier order fills first.
3. `NOTES.md`: the complexity of each operation and what dominates under heavy load.

### Stretch goals

- `cancel(order_id)` returns True once and False after.
- `submit(..., ioc=True)` fills what it can and never rests.
- Cancels do not make matching slow: the shipped test counts executed lines for 5,000 orders and 2,500 cancels, not seconds.
- A property test: random orders never leave the book crossed (best bid below best ask).

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Priority rules exactly right, including partial fills |
| Performance | Complexity stated and measured, not guessed |
| Design | Cancel does not make matching slow |
| Tests | Randomised invariant checks as well as examples |

### Time box

Two hours, shaped like a timed assessment.

### How to submit to yourself

```
cd companies/optiver/starter
make test
STRETCH=1 make test     # fails until cancel and ioc exist; the 100,000-order throughput test is included, the random invariant test is yours to write
```

## How to stand out

1. State complexity for every operation before and after your change.
2. Measure, then optimise: a ten-line benchmark beats an argument.
3. For cancel, consider lazy deletion and say what it costs in memory.
4. Write the invariant (book never crossed) as a randomised test.
5. Know your language's cost model: allocation, hashing, cache behaviour.
6. Practise one-hard-problem-in-75-minutes sittings; pacing is the skill.
7. Read the invitation for allowed languages and use the one you are fastest in.

## What candidates report

Optiver is a market maker, and the reports we found describe an online assessment rather than a project take-home. One candidate calls the HackerRank stage a "take home" because it can be started in a two-day window. Confidence is low: all reports are single accounts and we saw most as search snippets.

| | |
|---|---|
| Roles | Software engineer, graduate and campus roles in particular |
| Stack | Language options vary by report: C++, C#, Java and Rust in one, only C++ and Java in another; Optiver names C++, Java or Python as key languages |
| Time box | One hard question in about 75 minutes (2024 review); algorithmic problems of 2 to 3 hours in a 2-day window (another report); one hard question in 2 hours (a third) |
| Deliverable | Working solutions to algorithmic problems, plus short quizzes and reaction mini-games in one report |
| How it is graded | Unknown |

Reported content includes a topological-sort variant, implementing a class, designing a log server and planning data structures. Optiver's career kickstarter page for Amsterdam (read in full, undated, deadlines in February 2027) lists three steps: application, an online assessment sent after you apply (due about a week after the application deadline), then a technical interview. Its US campus FAQ, which does not load for us, is seen only as a search snippet listing the assessment, a behavioural phone screen and a virtual team interview over two to three weeks. Optiver's interview-tips article for engineers (read, 21 March 2025) says the interview is a technical discussion rather than "standard Leetcode puzzles or brainteasers", names C++, Java or Python as the key languages, and lists data structures and complexity, computer architecture, networking, concurrency and memory management; it does not mention an online assessment.

### Sources

- [Optiver interview tips for software engineers](https://www.optiver.com/join-us/stories/optiver-interview-tips-for-software-engineers/), read 2026-12-13, published 2025-03-21: languages, topics, "engaging technical discussions"; no online assessment mentioned
- [Optiver career kickstarter, tech (Amsterdam)](https://www.optiver.com/join-us/jobs/technology/amsterdam/career-kickstarter-tech-2/), read 2026-12-13, page undated (2027 deadlines): application, online assessment sent after applying and due 14 February 2027, then technical interview
- [Optiver US campus recruiting FAQs](https://optiver.com/na/en/events/optiver-us-campus-recruiting-faqs), seen via search snippet only (page redirects to a broken address), undated, read 2026-12-13: assessment, behavioural phone screen, virtual team interview over two to three weeks
- [Optiver interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Optiver-Interview-Questions-E243355.htm), seen via search snippets, undated except one 2024 review, read 2026-12-13: candidate reports of the assessment; we could not confirm which review says what
- [Optiver interview experiences (1point3acres interview section)](https://www.1point3acres.com/interview), seen via search snippets, undated, read 2026-12-13: a two-to-three-hour problem set inside a two-day window; we could not confirm the exact thread
- [Optiver discussions (Blind company page)](https://www.teamblind.com/company/Optiver), seen via search snippets, undated, read 2026-12-13: a thread on the SWE process is listed; its content is unconfirmed

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/optiver-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

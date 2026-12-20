---
company: Jane Street
slug: jane-street
reported_format: "Official guidance describes live technical interviews on programming; a take-home or online assessment is reported by some candidates but not confirmed by the company"
time_box: unknown
last_reviewed: 2026-12-13
---

# Jane Street take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/jane-street](https://thita.ai/take-home-assignments/jane-street?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/book.py` is a limit order book. Stage one is given: add, cancel, best bid and best ask. Implement matching: when an incoming order
crosses the book, it trades against resting orders with price-time priority, partial fills leave the remainder resting, and `add` returns the
trades.

### Requirements

1. Keep stage one working and add stage two matching with trades at the resting order's price.
2. Make `add` return trades as `(buy_id, sell_id, price, qty)`.
3. Write `NOTES.md` listing the invariants (for example, the book is never crossed after `add` returns) and how your tests check them.

### Stretch goals

- Price-time priority across several resting orders (`STRETCH=1 make test`).
- Partial fills with a resting remainder.
- Replace the linear scans with heaps or sorted price levels, and state the complexity of each operation.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No crossed book; every trade conserves quantity |
| Design | Data structures chosen for the operations that dominate |
| Tests | Property-style checks: random orders, then invariants |
| Communication | You narrate your reasoning while building in stages |

### Time box

90 minutes in one sitting. Practise talking out loud while you code.

### How to submit to yourself

```
cd companies/jane-street/starter
make test
STRETCH=1 make test
```

## How to stand out

1. Ask clarifying questions before coding; the official material says reasoning is part of the interview.
2. Use a real language and run your code; the company says pseudo-code is not the goal.
3. Write a tiny test first, then extend the problem in stages and keep the earlier tests green.
4. State invariants aloud and check them with a randomised test.
5. Name the complexity of each choice and when you would change it.
6. If you receive a take-home, ask the recruiter for the time limit and whether tools are allowed, since we could not confirm either.
7. Use the company's official mock interview page to practise the live format.

## What candidates report

We found no confirmed Jane Street take-home. The company's own pages describe live programming interviews. A few candidate
accounts mention an online assessment or take-home near the start of the process. Treat those as unverified.

| | |
|---|---|
| Roles | Software engineer, intern and quant developer roles in candidate accounts |
| Stack | Any real programming language is accepted in the live interview, per the company |
| Time box | Unknown for any take-home |
| Deliverable | Live: working code in a real language, built up over a round |
| How it is graded | Live interviews: how you reason, communicate and extend a problem (company blog and prep guides) |

**What is official.** Jane Street's pages say the technical interview runs over a video call, with in-person final rounds, and
that developer interviews are about programming, with working code and no pseudo-code. The company publishes a mock interview and a
preparation page.
**What is anecdotal.** One 1point3acres thread (seen via search, unreadable by us, undated) is described as a five-round process that included a take-home test, and another report calls its
take-home easy. The aced.io guide says senior-and-up candidates also have a project discussion. Coding rounds are said to start from an open-ended problem that is extended through the round.

### Sources

- [Jane Street: Preparing for a software engineering interview](http://www.janestreet.com/preparing-for-a-software-engineering-interview), read 2026-12-13, undated (2026 copyright footer only): technical interview over Zoom, in-person final rounds, any language, real code; no take-home mentioned
- [Jane Street blog: What a Jane Street dev interview is like](https://blog.janestreet.com/what-a-jane-street-dev-interview-is-like/), read 2026-12-13, published 2017-02-28 (Sebastian Funk): phone interview in a shared editor, memoization then cache eviction; nine years old
- [Jane Street: Mock interview](https://www.janestreet.com/mock-interview), read 2026-12-13, undated: video of two engineers on a retired question
- [aced.io: Jane Street software engineer interview guide](https://www.aced.io/guides/jane-street-software-engineer-interview), read 2026-12-13, page shows "updated 21 days ago" and mid-2026 data: about 60-minute remote screen that extends one problem, onsite of three to four ~70-minute rounds, no take-home listed
- [1point3acres interview reports](https://www.1point3acres.com/interview/), read 2026-12-13, undated (the specific thread seen via search returned HTTP 403, so it is not cited): a five-round process that included a take-home test, unverified

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/jane-street-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

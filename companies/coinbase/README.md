---
company: Coinbase
slug: coinbase
reported_format: "Varies by year and role: a timed online test (CodeSignal or HackerRank style), an older 90-minute take-home report, and a prep-site (Aced/Exponent, about Oct 2026) description of a final-step case-study take-home presented to a panel"
time_box: "Reports include 90 minutes; the final-round take-home time is unknown"
last_reviewed: 2026-12-13
---

# Coinbase take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/coinbase](https://thita.ai/take-home-assignments/coinbase?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory double-entry ledger for a wallet service. Accounts hold balances per currency. A transfer moves an amount between two accounts, and every transfer produces two ledger entries that sum to zero. Clients retry requests, so every transfer carries an idempotency key.

### Requirements

1. `transfer(key, src, dst, currency, amount)` using integer minor units (no floats).
2. Reject overdrafts, unknown accounts and non-positive amounts with distinct, typed errors.
3. A repeated key with identical arguments returns the original result; the same key with different arguments is an error.
4. `balance(account, currency)` and `history(account, limit, before)` with stable ordering.
5. A `verify()` function that checks every currency's entries sum to zero and every balance equals the sum of its entries.
6. Tests including repeated keys, concurrent-looking sequences and an overdraft at the boundary.

### Stretch goals

- A hold (authorise) and capture or release flow for pending amounts.
- A time-windowed query: total outflow from an account in the last N seconds, given a fake clock.
- Thread safety with a lock, and a test that shows why it is needed.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Entries always balance; retries never double-apply |
| Money handling | Integer units, explicit currency, no silent conversion |
| Design | Ledger is append-only; balances are derived or checked against it |
| Tests | Idempotency, overdraft boundary, verify() catches a planted corruption |
| Communication | Notes name the invariants and what would break them |

### Time box

Three hours; keep a separate 20 minutes to prepare a five-minute explanation, since a presentation step is reported for some loops.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask which format applies: online test, take-home or take-home plus presentation. Reports differ.
2. State your invariants first (entries sum to zero, balances never negative) and test them directly.
3. Never use floating point for money, and say so in the notes.
4. Treat idempotency as part of the API, including the case where the same key arrives with different data.
5. If a presentation is part of the loop, practise a short walk through: problem, design, one trade-off, one thing you would change.
6. Confirm deadlines and tools in writing, given reports of unclear communication.

## What candidates report

Coinbase is one of the few companies in this set where a take-home is mentioned by more than one source, but the sources disagree on format and span more than a decade. This page reports them as separate claims and gives an original practice task on a ledger, the core of a crypto exchange.

| | |
|---|---|
| Roles | Software engineers, including a staff-level candidate (Glassdoor, various years) |
| Stack | Unknown for take-homes; a staff report mentions CodeSignal |
| Time box | 90 minutes in a 2015 report and in another HackerRank report; unknown for the final-round take-home |
| Deliverable | A solved problem; a prep site says it is turned into a presentation |
| How it is graded | Unknown |

A prep-site guide (Aced, formerly Exponent; shown as updated about two months before our read, roughly October 2026) describes a final step in which a take-home business problem, like a case study for the role, is solved, turned into a presentation and presented to a panel in a 30-minute video call (about 15 minutes presenting). It covers product, engineering and design together and does not say the task is coding. That is secondhand and not from Coinbase. Glassdoor reports describe a 90-minute take-home test in 2015, a timed HackerRank test of about 90 minutes, and a staff candidate who got a CodeSignal task about a data structure for a time-based stream of data, which that candidate called closer to real work. Two candidates complain about communication: one had to chase the recruiter to receive a promised exercise, another received a test without warning. We read the Aced guide in full; the Glassdoor reviews were search snippets only (page returned 403).

### Sources

- [Coinbase interview process, Aced (formerly Exponent)](https://www.tryexponent.com/blog/coinbase-interview-process), updated about 2 months before read (relative date, roughly Oct 2026), read 2026-12-13: final-step take-home case study presented to a panel; four 60-minute final loops; live CodeSignal problem
- [Glassdoor interview listing, Coinbase](https://www.glassdoor.com/Interview/Coinbase-Interview-Questions-E779622.htm), reviews from 2015 onward (the 90-minute take-home review is dated 2015, the others undated in snippets), seen via search December 2026, read 2026-12-13 (snippets only, page returned 403): the 2015 90-minute take-home test, timed HackerRank and CodeSignal-style assessments and communication complaints, as summarised by the search tool

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/coinbase-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

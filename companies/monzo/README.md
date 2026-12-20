---
company: Monzo
slug: monzo
reported_format: "Official (March 2022 post): a take-home or a pair coding exercise for backend roles, then systems design and behavioural rounds; no time limit stated"
time_box: "no time limit stated by Monzo; one candidate reports 5 to 6 hours"
last_reviewed: 2026-12-13
---

# Monzo take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/monzo](https://thita.ai/take-home-assignments/monzo?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a small tool that turns standing orders into the payments that are due in a date range, then submits them. You choose the language. A standing order has an `id`, an `account`, an `amount_minor` (integer), a `currency`, a `day_of_month` (1 to 31), a `start` date and an optional `end` date. Submission goes through an injected function, `submit(payment, idempotency_key)`, which may raise a transient error. The tool must never make a real network call in its tests.

### Requirements

1. For a date range, produce every due payment. A `day_of_month` later than the month's last day (31 in February) is paid on the last day of that month. A due date that falls on a Saturday or Sunday, or on a date in an injected `holidays` set, moves forward to the next day that is neither.
2. Payments are listed sorted by due date, then by standing-order id, and a payment is included according to its shifted date, so one whose date moves across the end of the range is in or out of the range accordingly, and never appears twice.
3. Submit the payments through the injected `submit`, with the idempotency key `<id>:<original due date>`. Retry a failing submission up to three attempts in total, then record the payment as failed and carry on with the rest.
4. Submit concurrently with a configurable cap on simultaneous submissions, while keeping the report deterministic for tests.
5. Report each payment as `paid` or `failed` with its attempt count, sorted as in requirement 2, and say the run is partial when any payment failed.
6. A README covering structure, how to run and test, and trade-offs, as Monzo says reviewers expect. Do not add features nobody asked for.

### Stretch goals

- Add a per-account rate limit using an injected clock.
- Accept a set of already-paid idempotency keys and skip those, so a re-run after a crash does not pay twice.
- Explain in prose how you would make the run resumable after a crash.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Month-end clamping, weekend and holiday shifts and ordering are right, and each payment is submitted once per run |
| Design | Date rules separated from submission; clear, justified use of concurrency primitives |
| Tests | 31 January into February, a leap year, a holiday on the Monday after a weekend due date, a payment that fails twice then succeeds, one that always fails |
| Communication | README that lets a reviewer run and follow it |

### Time box

Monzo states no limit; one candidate reports 5 to 6 hours. Set your own budget (about four hours is enough here) and say what it was.

### How to submit to yourself

There is no starter for this company, since Monzo lets you choose the language. Write tests in your language's standard framework. Self-check list:

- a standing order on the 31st pays on 28 February in a common year and 29 February in a leap year;
- a payment due on a Saturday moves to Monday, and to Tuesday when Monday is in the holiday set;
- a submission that raises twice then succeeds is recorded as paid with three attempts;
- a permanently failing payment is reported, the run continues, and the report is marked partial;
- output order is the same on every run, whatever order the submissions finish in.

## How to stand out

1. Take the README seriously. Monzo's post says the reviewer uses it to guide the call and expects structure, setup and trade-offs.
2. Do exactly what the task sheet asks. The post says extra functionality earns no bonus.
3. Choose a language you can explain deeply; the post says it is not a test of language knowledge, but you will discuss data structures and performance in it.
4. Be ready to talk about scaling and retries. Reports mention those questions.
5. Make tests part of the design, not an afterthought. One engineer's account says testing and concurrency choices were the substance.
6. If you take on deliberate technical debt, say so in the README. One candidate explained theirs in the review.
7. Decide between take-home and pair exercise on purpose, and ask the recruiter how long the paired one is.

## What candidates report

Monzo describes its backend engineering interview process publicly. You choose between an asynchronous take-home and a paired coding exercise, the take-home has no stated time limit, and it is reviewed in a call. The official post is from March 2022 (more than two years old), so the stages may have changed; current task content is not public.

| | |
|---|---|
| Roles | Backend engineering (official post); other engineering roles may differ |
| Stack | Any language you choose for the take-home; older reports mention Go for the company's own code |
| Time box | No time limit stated for the take-home (official); one candidate reports 5 to 6 hours in Java (undated) |
| Deliverable | A small program that works as described, plus a README on structure, setup and trade-offs (official) |
| How it is graded | Working code matching the task sheet, layout and idiom, understanding of data structures; extra features earn nothing (official) |

**Official (blog post dated 23 March 2022).** Monzo's engineering blog lists stages: an initial call, a take-home or pair coding exercise, systems design and behavioural. For the take-home you write a small program in your own IDE and language and send it back. Reviewers read the code and try it before the call, and the review is a screen-share walk-through guided by your README, covering language choice, design, data structures and performance. The paired option implements functions against provided unit tests with an engineer; the post gives its length two ways, so check with your recruiter.

**Anecdotal.** An undated engineer account says the test was mostly about design decisions such as testing, concurrency primitives and object-oriented design. Candidate reports (seen only as undated search snippets) mention a web crawler as a common task and questions about scaling, retries and data structure trade-offs, but we found no recent official task description.

### Sources

- [Demystifying the backend engineering interview process (Monzo)](https://monzo.com/blog/2022/03/23/demystifying-the-backend-engineering-interview-process), read 2026-12-13: official stages, take-home and pair options, review call
- [Glassdoor interview reviews for Monzo](https://www.glassdoor.com/Interview/Monzo-Bank-Interview-E1557148.htm), seen via search snippets 2026-12-13, individual reviews undated: candidate account of the take-home
- [Jointaro interview experiences for Monzo](https://www.jointaro.com/interviews/companies/monzo/), seen via search snippets 2026-12-13, specific post not re-confirmed (dated 2019; listing page linked, not the post): older candidate report (post: Backend engineer, London, 2019 (Jointaro))

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/monzo-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

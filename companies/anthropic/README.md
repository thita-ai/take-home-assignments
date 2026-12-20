---
company: Anthropic
slug: anthropic
reported_format: "Performance-engineering take-home (optimise code on a simulated accelerator, scored by cycle count); other roles report a timed CodeSignal assessment or a short product-style take-home"
time_box: "2 hours for the published performance test (was 4); about 90 minutes for the CodeSignal assessment reported by candidates"
last_reviewed: 2026-12-13
---

# Anthropic take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/anthropic](https://thita.ai/take-home-assignments/anthropic?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/store.py` is a pretend remote data store: every call costs one round trip and increments `store.calls`. It offers
single-record lookups (`get_customer`, `get_plan`) and batch lookups (`get_customers`, `get_plans`, up to 50 ids per call).
`starter/report.py` builds a billing report for a list of customer ids and is correct but slow: two calls per customer, 400
calls for 200 customers. Make it cheaper without changing what it returns.

### Requirements

1. `build_report()` must return exactly the same rows: one per existing id, in input order, duplicates kept, unknown ids
   skipped, a missing plan reported as `"none"` with price 0.
2. Do not edit `store.py` or the existing tests.
3. Write a short `NOTES.md`: the call count before and after each change, and how you convinced yourself the output is identical.

### Stretch goals

- At most 206 calls: stop re-fetching plans you already have (`STRETCH=1 make test`).
- At most 6 calls: batch both customers and plans.
- Explain the lower bound for 200 ids with a 50-id batch limit, and what changes if the batch limit were 10.
- Add a tiny wrapper that counts calls per method, so you can show where the cost went.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Tests pass with duplicates, unknown ids and a missing plan; no assumptions about the data |
| Optimisation | Measures first, finds the dominant cost, removes it, keeps the order |
| Tooling | A small helper (calls per method) instead of guessing |
| Notes | Before and after numbers, reasoning, and what you would try next with more time |

### Time box

Two hours, to match the published performance test. Stop at two hours and write the notes with whatever you have.

### How to submit to yourself

```
cd companies/anthropic/starter
make test                 # baseline: passes
STRETCH=1 make test       # the two stretch tests fail until you optimise
```

Then review your `NOTES.md` as if a stranger had written it: could they reproduce your call counts?

## How to stand out

1. Read the cost model (one call, one round trip) before touching code, and say in your notes which call dominates and why.
2. Build a tiny profiler (calls per method) first. The published test is described as rewarding tooling judgment, not just clever tricks.
3. Keep the correctness test running after every change. A cheap wrong answer scores nothing.
4. Report your numbers honestly: baseline, each step, final. Reviewers can see when numbers are rounded to look good.
5. Write down what you did not try and why. A clear "next steps" section shows you know where the headroom is.
6. Follow the AI-tool rule in the invitation exactly. If it is silent, ask the recruiter before using an assistant.
7. Respect the time box. A clean two-hour submission beats a sprawling eight-hour one.

## What candidates report

Anthropic is one of the few companies that has published how one of its take-homes works, but only for one team. The
performance-engineering team describes its test on the company engineering blog (21 January 2026). For other roles,
candidates and prep sites report a timed online assessment or a short take-home, and the format varies by team. Confidence is
medium: the official source is current and readable, but it covers only the performance-engineering role. Treat the
invitation email as the source of truth.

| | |
|---|---|
| Roles | Performance engineering (official post); software engineer roles, including one growth engineer report (candidate reports) |
| Stack | A Python simulator of an accelerator (official post and public repo); other roles not stated |
| Time box | 2 hours today, 4 hours in the first version (official post); about 90 minutes for the CodeSignal assessment (Hello Interview, interviewing.io, undated 2026 pages); about 2 hours for the one growth take-home report (November 2026) |
| Deliverable | Faster code, measured in simulated clock cycles (official post) |
| How it is graded | Cycle count on the simulated machine (official). The post also says the test was designed to separate candidates and that candidate scores correlate with past work; the post gives no pass mark for the current test, and we do not know how the hiring team weighs the number against the rest of the process. |

**What is official.** The post is dated 21 January 2026 and written by a lead on the performance-optimisation team. Candidates get a
simulated accelerator with TPU-like features and a slow program (a parallel tree traversal), and make it faster. The first
version hid a bug that candidates had to find, which tested whether they would build their own debugging tools. The time
limit was cut from four hours to two, mainly because long windows were hard to schedule. The team rewrote the test after
newer AI models beat most candidates. Anthropic's general candidate guidance asks people not to use AI on take-homes unless told
otherwise, and AI use was explicitly allowed for this one. The original version is public as
[`anthropics/original_performance_takehome`](https://github.com/anthropics/original_performance_takehome). Its README says the
2-hour version started from 18,532 cycles, lists benchmark results for Claude models, and invites anyone who gets below 1,487
cycles to email their code to the performance recruiting team. It gives no date.

**What is anecdotal.** Hello Interview describes a timed 90-minute CodeSignal assessment, not a multi-evening take-home
(page undated, titled 2026), and interviewing.io says most people it spoke to took a 90-minute CodeSignal assessment, that it
seems role-dependent and is "in flux" (undated, based on 2026 conversations). A PracHub write-up dated 24 November 2026 for a
growth engineering role describes a take-home of about two hours, followed by a review round: create an API key and make a first
request to find where new users get stuck, propose two experiments, pick one as an A/B test and define the metric. That is a
product-analysis task rather than a coding puzzle. Each of these is a single report or an undated page.

**Our inferences, not stated by Anthropic.** That the cycle-count threshold in the public repo is a hiring cut-off for the take-home, and
that candidate scores were widely spread, are our reading of the post and repo, not their words.

### Sources

- [Engineering at Anthropic: designing AI-resistant technical evaluations](https://anthropic.com/engineering/AI-resistant-technical-evaluations), 21 January 2026, read 2026-12-13: the official description, time limits and AI rules
- [anthropics/original_performance_takehome](https://github.com/anthropics/original_performance_takehome), undated README, read 2026-12-13: the public version of the challenge and its cycle benchmarks
- [Hello Interview: Anthropic software engineer guide](https://www.hellointerview.com/guides/anthropic/swe), undated (title says 2026), read 2026-12-13: timed 90-minute CodeSignal assessment
- [Candidate write-up: Anthropic growth SWE loop with a take-home](https://prachub.com/interview-experiences/anthropic-software-engineer-interview-experience-growth-swe-loop-with-a-take-home-and-a-slop-review), 24 November 2026, read 2026-12-13: roughly two-hour product-style take-home (one candidate)
- [interviewing.io: Anthropic interview questions](https://interviewing.io/anthropic-interview-questions), undated (based on 2026 conversations), read 2026-12-13: most people took a 90-minute CodeSignal assessment; format varies by role and hiring manager

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/anthropic-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

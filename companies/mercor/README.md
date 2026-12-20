---
company: Mercor
slug: mercor
reported_format: "Conflicting reports: a 72-hour engineering take-home after an AI interview in one guide; a 2026 article says take-homes were dropped"
time_box: "72 hours (one guide); 60-minute solo challenge and HackerRank sections also reported"
last_reviewed: 2026-12-13
---

# Mercor take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/mercor](https://thita.ai/take-home-assignments/mercor?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/cache.py` puts a `ReadThroughCache` in front of a slow `loader(key)`. The baseline calls the loader every time. Build the caching logic and measure its effect with a fake clock and two access patterns. No target is given: decide whether you are optimising hit rate, memory or freshness, and say so.

### Requirements

1. Keep the baseline tests green: the loader's value is returned, loader errors propagate, `stats()` starts at zero.
2. Serve a repeated key from memory; count `hits` and `misses` so `stats()["hit_rate"]` is correct.
3. Never hold more than `capacity` keys; evict the least recently used one (a read counts as use).
4. An entry whose age reaches `ttl` is reloaded.
5. A loader error is never cached.
6. `NOTES.md`: state what you optimised for, with a table of hit rate for 1,000 requests under two access patterns (for example uniform keys and a few hot keys) at two capacities.

### Stretch goals

- Expired entries are dropped before any live entry is evicted.
- `invalidate(key)` forces the next read to reload; unknown keys are ignored.
- Describe in prose what changes when callers are threads: one load per key at a time, and what to do when a load is slow.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Eviction order and expiry on exact boundaries; failures not cached |
| Design | No hidden wall-clock use; the clock is injected |
| Measurement | You state the target and show numbers for two access patterns |
| Communication | Trade-offs written down, since the target is yours to choose |

### Time box

Four hours. Decide your target in the first ten minutes and write it at the top of the notes.

### How to check yourself

```
cd companies/mercor/starter
make test                 # baseline passes; requirement and stretch tests are skipped
STRETCH=1 make test       # requirement and stretch tests fail until you build the cache
```

Requirements 2 to 5 are the `Requirements` tests, and the first two stretch goals are the `Stretch` tests.

## How to stand out

1. Confirm the format with the recruiter first. Sources conflict on whether a take-home exists in your loop at all.
2. If the task is open-ended, write down what you are optimising before you code. One reviewer says no target was given, so choosing and justifying one is part of the work.
3. Measure. A table of hit rates under two access patterns is worth more than adjectives.
4. Make the project run in one command; one guide says evaluators run your code.
5. Prepare for a system design conversation afterwards. The cache you built is a natural lead into invalidation, stampedes and failure.
6. Keep tests deterministic with an injected clock rather than sleeps.
7. Do not rely on the 72-hour figure to over-build. Reviewers read a focused project faster than a sprawling one.

## What candidates report

Sources about Mercor disagree. A December 2026 internship guide describes a 72-hour take-home project. A July 2026 article (updated November) says Mercor dropped take-homes for whiteboard and design interviews. Ask your recruiter.

| | |
|---|---|
| Roles | Software engineer (reports differ by loop); the 72-hour figure comes from an internship guide |
| Stack | Unknown |
| Time box | 72 hours to return a project (one guide); a 60-minute solo challenge and a three-section HackerRank assessment are separately reported |
| Deliverable | Engineering project that evaluators run (one guide) |
| How it is graded | Not published; one Glassdoor review (snippet only) says the optimisation target was not stated |

**What conflicts.** An Extern internship guide (last updated December 2026; intern scope) describes the funnel as an AI interview, a 72-hour take-home engineering project, a system design super day of up to five hours and background checks with past managers, and says evaluators run your code. A SocialTalent article (27 July 2026, updated 30 November 2026) says Mercor has junked take-home assignments for whiteboard and systems-design discussions, quoting its head of product as reported by another outlet, and adds that Mercor still runs one round checking how candidates use AI tools. Both may be true for different roles, teams or months; the guide is for interns and the article is not.

**Other formats, one report each.** A Glassdoor review describes an open-ended take-home about optimising a batching system with no target given; we saw it only as a search snippet and could not open the review. PracHub posts describe a 60-minute solo coding challenge with a separate code review, and a three-section HackerRank assessment; PracHub returned 403 to us, so these are snippets too and undated here.

### Sources

- [Mercor internship guide (Extern)](https://www.extern.com/post/mercor-internship-guide), read 2026-12-13, page shows "last updated December 2026" and intern postings from August to October 2026: AI interview, then a 72-hour take-home engineering project whose code evaluators run, then a system design super day; internship scope only
- [Mercor killed the take-home test (SocialTalent)](https://www.socialtalent.com/blog/latest-news/mercor-take-home-test-whiteboard-interviews-ai), read 2026-12-13, published 2026-07-27, updated 2026-11-30: says Mercor moved from take-homes to whiteboard and systems-design interviews, a second-hand report of a Mercor product head's remarks
- [Mercor interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Mercor-Interview-Questions-E9031572.htm), seen via search 2026-12-13, individual review not opened and undated here: open-ended batching-optimisation take-home with no stated target
- [Mercor interview experiences (PracHub)](https://prachub.com/interview-experiences), seen via search 2026-12-13, pages returned 403 so snippets only, undated: a 60-minute solo coding challenge with a code review; a three-section HackerRank assessment

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/mercor-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

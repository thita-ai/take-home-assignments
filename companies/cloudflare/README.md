---
company: Cloudflare
slug: cloudflare
reported_format: "Varies by role: the company published a short full-stack Workers exercise for 2020 interns; candidates report take-home coding exercises and a multi-day Workers API project for other roles"
time_box: "An afternoon (official, 2020 interns); under a day to two days (candidate reports)"
last_reviewed: 2026-12-13
---

# Cloudflare take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/cloudflare](https://thita.ai/take-home-assignments/cloudflare?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/edge_cache.py` has a `handle(request, origin, now, cache, ttl=60)` function that sits in front of a slow origin server. Today it passes every request straight through. Make it behave like a real edge cache: repeat GETs for the same URL within the TTL are answered without calling the origin, and the cache never serves something it should not.

### Requirements

1. Keep the baseline tests passing, including pass-through of origin errors and of non-GET requests.
2. Never read the clock yourself: `now` is injected, and so is the origin.
3. Write `NOTES.md` on the cases you considered: expiry at exactly the TTL, errors, a write to a URL you hold in the cache, and what a stale entry costs.

### Stretch goals

- `STRETCH=1 make test`: HIT within the TTL, MISS after it, never cache a non-200, and invalidate a URL when a write to it passes through.
- Bound the cache size and evict the least recently used entry; test it.
- Serve a stale entry while refreshing, and say what you gain and risk.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Core behaviour first; the cache never changes a body or serves a failure |
| Design | Small pure functions; the clock, origin and cache are injected |
| Tests | Edge cases from your notes become tests |
| Communication | Notes state the trade-offs, not only the result |

### Time box

An afternoon: about three hours, matching the official "no more than an afternoon" for the 2020 intern exercise. Stop and write the notes.

### How to submit to yourself

```
cd companies/cloudflare/starter
make test
STRETCH=1 make test
```

Then read your code as a reviewer who cares about wasted requests.

## How to stand out

1. Finish the base behaviour before any extras. The official 2020 post names the opposite habit as the common one.
2. Count your origin calls. Wasted requests are the example the 2020 post gives of sloppy work.
3. Make the code readable: run a formatter, name your constants, keep functions short.
4. Do not special-case the first request; a cold cache is just an empty dict.
5. If you build on Workers, read the platform docs first; the 2020 brief allowed looking things up, and wrong guesses about the API cost time.
6. Deploy early to the free subdomain so deployment is not a last-minute surprise.
7. Write down what you did not do and why.

## What candidates report

Cloudflare described one of its take-homes itself, in a June 2020 blog post: a small A/B-test exercise on its Workers platform given to 2020 intern applicants. That is more than six years old and covers interns only. Current engineering roles are covered only by scattered candidate reports that differ in length and content, so the format is team dependent.

| | |
|---|---|
| Roles | Software engineering interns (official post, June 2020); solutions, product and engineering candidates in later anecdotes |
| Stack | JavaScript on Cloudflare Workers, deployed with the Wrangler CLI (official post); for other roles, building services on Cloudflare infrastructure (candidate reports) |
| Time box | "No more than an afternoon" (official post); under a day and two days in different candidate reports |
| Deliverable | A deployed Worker plus code; for other roles, a service or API |
| How it is graded | Official post: core behaviour first, readable code, no wasteful requests, extras only after the base works |

**Official.** The 2020 exercise: a Worker calls an API that returns two URLs, picks one at random, fetches that page and returns it. Extra credit was optional: rewriting page content, remembering a visitor's variant in a cookie, and deploying to a domain you already owned. The author noted common problems: hard-coding a URL, copying the whole array instead of one entry, supporting only exactly two variants, fetching both pages and discarding one, and attempting extras before the base worked.

**Anecdotal.** Glassdoor interview reviews for Cloudflare, seen via search in December 2026 and not confirmed on the individual pages (the review pages did not load when we tried), describe the loop as an initial interview, a take-home coding exercise finished in under a day, a technical interview with the team manager, then an offer. Other snippets mention a final-round take-home asking for a scalable API on Workers over two days, one complaint of receiving no feedback, and one of having to register and set up accounts for a different role's assignment. A Taro page for a June 2023 intern experience (seen via search, page did not load) mentions a build-and-deploy task on Cloudflare infrastructure. These come from different roles and years, review dates are unknown, and we cannot tie each claim to one review, so treat them as pointers, not facts.

### Sources

- [Lessons from the 2020 intern assignment, Cloudflare blog](https://blog.cloudflare.com/lessons-from-the-2020-intern-assignment/), published 23 June 2020, read 2026-12-13: the official description of the exercise, extra credit and common mistakes (interns only)
- [Glassdoor interview reviews for Cloudflare](https://www.glassdoor.com/Interview/Cloudflare-Interview-Questions-E430862.htm), software and other roles, seen via search 2026-12-13, review dates unknown: take-home between a first interview and a manager technical interview; a longer final-round take-home
- [Taro: Cloudflare interview experiences](https://www.jointaro.com/interviews/companies/cloudflare/), a software engineer intern experience dated June 2023, seen via search 2026-12-13: a build-and-deploy task on Cloudflare infrastructure

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/cloudflare-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

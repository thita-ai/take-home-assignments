---
company: Slack
slug: slack
reported_format: "Varies by role and year: a code-review exercise for senior engineers in recent reports; older reports describe building a small app or implementing a protocol"
time_box: "Reports range from about 1.5 hours of work to a 4-hour window, 24 hours, or untimed; 2018 front end report about a week"
last_reviewed: 2026-12-13
---

# Slack take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/slack](https://thita.ai/take-home-assignments/slack?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A teammate has opened a pull request that adds "coupon redemption" to a small shop API: a customer applies a code at checkout and gets a discount. Review the change below as you would for a real team. Write your review as a file, `REVIEW.md`, with a summary, a list of blocking comments, a list of non-blocking comments and one question for the author.

```python
# coupons.py (new file in the pull request)
import time

coupons = {}      # code -> {"percent": int, "max_uses": int, "used": 0, "expires": unix ts}
redemptions = []  # every successful redemption

def create(code, percent, max_uses, expires):
    coupons[code] = {"percent": percent, "max_uses": max_uses, "used": 0, "expires": expires}

def redeem(user, code, cart_total, client_percent=None):
    c = coupons.get(code)
    if c is None:
        return cart_total
    if c["expires"] < time.time() and c["used"] < c["max_uses"]:
        pct = client_percent or c["percent"]
        c["used"] += 1
        redemptions.append({"user": user, "code": code})
        return cart_total - cart_total * pct / 100
    return cart_total

def undo(user, index):
    r = redemptions.pop(index)
    coupons[r["code"]]["used"] -= 1

def user_redeemed_before(user, code):
    return any(r["user"] == user and r["code"] == code for r in redemptions)
```

### Requirements

1. At least five distinct problems named, each with a reason and a suggested fix. Sort them by how much they would hurt in production.
2. Separate must-fix from nice-to-have, and say why for each.
3. Propose the smallest change that makes the module safe to merge, as a short patch in `REVIEW.md`.
4. List the tests you would ask for.

### Stretch goals

- Replace the in-memory dicts with a design that survives a restart and two workers redeeming at once. Describe it in under one page.
- Add a second reviewer pass for operational concerns: logging, metrics, alerting.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Finds the real defects (the expiry comparison is inverted, client-supplied percent is trusted, two requests can pass the max-uses check together, undo lets any user reverse another's redemption, float money, unbounded in-memory state, per-user reuse never checked) |
| Prioritisation | Blocking and non-blocking are clearly separated |
| Tone | Comments are specific, kind and actionable |
| Design | Mentions persistence, atomic updates and idempotency without over-engineering |
| Tests | Names the cases that would have caught each defect |

### Time box

Two hours for the review and patch. Reports range from about 1.5 hours of work to a four-hour window, so this sits at the short end; our own choice.

### How to submit to yourself

Compare your list with a friend's, or read it back a day later and ask whether each blocking comment would survive a pushback from the author.

## How to stand out

1. Lead with a two-sentence summary of what the change does and your overall verdict, before the list of problems.
2. Rank comments. A reviewer who flags twenty things equally has not helped the author.
3. Tie each comment to a failure you can describe: "two checkouts can both pass the max-uses check before either increments the counter, so a one-use code is spent twice".
4. Ask a real question where you are unsure, instead of asserting.
5. Show the fix for the top one or two comments, not only the diagnosis.
6. Say what you would not review in this pull request, such as naming or formatting, and why.
7. If the exercise allows a written summary, state the assumptions you made about scale and about who calls `redeem`.

## What candidates report

This page is about Slack, the messaging company that is part of Salesforce, and nothing else. Reports of its take-home are mixed. The most recent ones describe
reviewing a teammate's change rather than writing code from scratch. Older ones describe building something. We found no official description, so treat
all of it as anecdote.

| | |
|---|---|
| Roles | Senior and staff software engineer (code review, design docs), front end, infrastructure (older reports) |
| Stack | Not stated in the code-review reports; a 2017 infrastructure report describes a memcached-style command set |
| Time box | A 4-hour window in one senior report; about 1.5 to 4 hours of work in others; 24 hours in others; untimed in some; about a week in a 2018 front end report |
| Deliverable | Review comments on a new feature in a pull-request-like view; or a small application, built from scratch, that calls APIs |
| How it is graded | Unknown. One report says a loop with coding, system design and behavioural rounds follows |

**What recurs.** The newer senior reports lean towards code review: you are handed a teammate's feature and are expected to find problems. One mentions
a HackerRank environment shaped like a pull request. Another mentions a buggy codebase and slow service responses. After the exercise, candidates describe a
virtual loop with coding, system design and behavioural rounds.

**What is a single report.** The memcached-style commands (get, set, delete, gets and cas) come from one 2017 account. The staff-level design docs with a
small backend to extend come from one account. The one-week front end project is a 2018 account. The complaint about no feedback appears in a few reports,
the 2017 one and a 2025 one.

### Sources

Glassdoor and Taro refused or rate-limited our fetcher on 2026-12-13 (HTTP 403 and 429), so no review was opened. Claims come from search-result summaries and are cited as listings. Review dates are as stated in those summaries or in Taro listing titles; "undated" where none.

- [Glassdoor interview listing for Slack, Glassdoor](https://www.glassdoor.com/Interview/Slack-Interview-Questions-E950758.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): take-home code review, times from about 1.5 hours to 24 hours, mixed views (senior software engineer; one review dated August 2025, one 2026); untimed take-home with design docs and a small backend (staff software engineer); one-week project (front end engineer); write an application from scratch against APIs, then onsite, system design and behavioural rounds (generic take-home build)
- [Taro: Slack interview experiences, seen via search, December 2023 and March 2017](https://www.jointaro.com/interviews/companies/slack/), read 2026-12-13 (HTTP 429, not opened; dates from listing titles): December 2023 code review in a pull-request-like HackerRank environment (Denver, senior); March 2017 memcached-style commands (infrastructure), template rejection

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/slack-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

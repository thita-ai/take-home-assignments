---
company: Shopify
slug: shopify
reported_format: "Official engineering blog (2022): Life Story interview, 40-minute CoderPad coding exercise, 75-90 minute pair programming session, 60-minute technical deep dive; no take-home described"
time_box: "Official guide: 40 minutes coding exercise, 75-90 minutes pair programming, 60 minutes deep dive; no take-home time box"
last_reviewed: 2026-12-13
---

# Shopify take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/shopify](https://thita.ai/take-home-assignments/shopify?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a storefront shipping-options calculator as a library. A shop has shipping rates, each with a carrier, a destination
zone, a weight band (in grams, lower bound inclusive, upper bound exclusive), a price in cents and an estimated number of
delivery days. Given a cart (items with a weight and quantity) and a destination zone, return the shipping options the shopper
can choose from.

### Requirements

1. `options(cart, zone)` totals the cart weight and returns every rate that matches the zone and weight band, cheapest first.
2. Ties on price are broken by fewer delivery days, then by carrier name, so the order is the same on every run.
3. A shop-wide free-shipping threshold (cart subtotal in cents) makes the cheapest option free, and only the cheapest. The
   other options keep their prices.
4. An item flagged `ships_with: ["carrier-a"]` restricts the cart to those carriers; if the restrictions of different items
   leave no common carrier, return an error that names the items in conflict.
5. A `max_days` filter drops slower options. If it drops all of them, say so explicitly rather than returning an empty list.
6. Money is integer cents. Zero or negative quantities and unknown zones are errors.
7. Tests for every rule above.

### Stretch goals

- Split a cart across two carriers when no single carrier has a rate for the full weight, and show the combined price.
- A `explain(cart, zone)` that says why each rejected rate was rejected.
- Rate tables loaded from a JSON file, with validation that two bands for the same carrier and zone never overlap.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Working solution | Options, ordering, free-shipping and restrictions all work, with early runs of the code |
| Narration | You state the plan and the edge cases before typing |
| Testability | Pure functions over plain data; a test needs no setup beyond building a small rate table |
| Edge cases | Weight exactly on a band boundary, cart exactly at the threshold, conflicting restrictions |
| Trade-offs | You can say what you would change with ten thousand rates |

### Time box

Ninety minutes of building, then fifteen minutes writing what you would change. Practise talking out loud with a friend as the observer.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Read Shopify's own guide first; it tells you what each round measures.
2. Narrate. The guide says coding exercises are about communication, so state the plan before the first line.
3. Run code early and often, as the guide advises, rather than writing 60 lines and hoping.
4. Prefer a small working core you can extend over a half-built perfect design.
5. Name edge cases and testability out loud: expiry, zero, duplicates.
6. For the deep dive, pick a team project you owned, not a solo side project, and be ready to say what you would change.
7. For the Life Story, prepare real examples for impact, trust and self-awareness; it is a conversation, not a pitch.

## What candidates report

Shopify has published its technical interview process on its engineering blog, so most of this page rests on a primary source. The important finding is negative: the official guide describes live rounds, not a take-home. The practice task is therefore built for the pair-programming round, which is the one people most often under-prepare for.

| | |
|---|---|
| Roles | Individual-contributor technical roles (developers, data scientists); leadership roles add team-specific rounds |
| Stack | Your choice of language unless the team says otherwise; front-end candidates work in HTML, CSS and JavaScript, including TypeScript and frameworks such as React |
| Time box | 1 hour Life Story, 40 minutes coding, 75-90 minutes pairing, 60 minutes deep dive |
| Deliverable | Working code written live, then a conversation about past projects |
| How it is graded | Problem solving, communication, code quality, edge cases and testability; Life Story is scored on five named traits |

The guide, dated July 2022, lists four stages. The Life Story is a one-hour conversation with a recruiter, scored on impact, readiness, trust, engagement and self-awareness. The coding exercise is 40 minutes on CoderPad with a developer or data scientist, in the language you are most comfortable with. The pairing session is remote and runs 75 to 90 minutes: you drive, your partner observes and asks about your approach, and you can use online references. The technical deep dive is a 60-minute conversation about one or two projects you know well. The guide says a thoughtful but incomplete solution is preferred to a finished but fragile one.

A search snippet from interviewing.io describes a decentralised loop where you interview for a specific team, with two pair-programming sessions onsite and system design for senior candidates. One candidate report, seen only as a snippet, says LLM use was allowed in a pairing round. We could not confirm that from a Shopify source, so treat it as unverified and ask your recruiter.

We found no public report of a take-home for Shopify engineering roles as of December 2026.

### Sources

- [Nail your technical Shopify interview, Shopify Engineering](https://shopify.engineering/nail-your-technical-shopify-interview), published 2022-07-07, read 2026-12-13: four stages, time boxes, evaluation traits, online references allowed, incomplete-but-thoughtful guidance
- [Shopify interview questions, interviewing.io](https://interviewing.io/shopify-interview-questions), undated, seen via search 2026-12-13 (snippet only): team-specific loop, two pairing sessions, system design for senior candidates
- [Glassdoor listing: Shopify interview review, Glassdoor](https://www.glassdoor.com/Interview/Shopify-Interview-Questions-E675933.htm), review date not shown in the snippet, seen via search 2026-12-13 (snippet only; page returned 403): one report that LLM use was permitted in a pairing round, unverified

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/shopify-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Discord
slug: discord
reported_format: "Take-home after a phone screen, chat-flavoured tasks (a chat server, a collaborative editing API, emotes design), followed by an onsite"
time_box: "one March 2023 Blind comment says the recruiter cautioned to use all three days; hours of work unknown"
last_reviewed: 2026-12-13
---

# Discord take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/discord](https://thita.ai/take-home-assignments/discord?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small in-memory job queue with a status feed: producers submit jobs to named queues, workers claim and complete or fail them, failed jobs retry a limited number of times, and watchers subscribe to a queue's status feed and can also page through its history.

### Requirements

1. Every queue has a strictly increasing event sequence number; jobs are claimed in priority order, then submission order.
2. History paging by cursor that stays correct while new events arrive.
3. Only registered workers can claim; only the claiming worker can complete or fail a job; errors are explicit.
4. Tests with several watchers, and `NOTES.md` on how this would scale across machines.

### Stretch goals

- Cancel and re-prioritise queued jobs, visible in history and to watchers.
- Rate-limit submissions per producer with an injectable clock.
- Describe how you would shard queues and keep ordering.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Ordering and pagination hold under interleaving |
| Design | Delivery to watchers separated from storage |
| Tests | Deterministic multi-watcher tests |
| Scale thinking | Notes name bottlenecks honestly |

### Time box

Five hours. This is our choice: the reports say the deadline was three days, not how much work was expected.

### How to submit to yourself

No starter is provided for this company. Create a `solution/` folder with a `tests/` folder and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Ask the recruiter what time is expected; one account suggests it is open-ended.
2. Before you code, list the behaviours a user would notice (ordering, edits, permissions) and write them as invariants.
3. Make cursor pagination explicit; offset paging breaks with new messages.
4. Show how you handle a slow consumer.
5. Keep your design easy to extend by one feature on a follow-up call.
6. Write notes that read as a design doc, not a diary.
7. Read Discord's own interview prep post (dated 6 September 2023) before you start; we could not read its text.

## What candidates report

Candidates report Discord take-homes that are close to the product: chat, collaboration and emotes. The reports are mixed to negative and come from review sites and Blind. We found no official description.

| | |
|---|---|
| Roles | Software engineer (senior, staff), ML roles |
| Stack | Unknown; a telnet chat server is named in one report |
| Time box | One 2023 Blind comment says the recruiter cautioned to use all three days; no working hours stated |
| Deliverable | Working code or a design for a chat-style system; ML roles present a case study |
| How it is graded | Unknown; some candidates complain of unfair tasks or no response |

Dated reports run from March 2023 to June 2025. Tasks named by candidates include rebuilding functionality in a chat, a chat server over telnet, designing a collaborative-editing to-do API and designing emotes. The loop described is: phone screen, take-home, follow-up call, then a day of six or seven interviews. Some reviewers say they received only a template rejection.

### Sources

- [Blind: take home test with Discord, posted 17 March 2023](https://www.teamblind.com/post/take-home-test-with-discord-n07wuyym), read 2026-12-13 (page loaded): the original post says the take-home ended in a template rejection with no feedback; a comment dated 19 March 2023 from a self-described Discord interviewee says the loop was phone screen, a take-home they were cautioned should use "all three days", a follow-up call, then an 8-5 onsite of six or seven interviews
- [Taro: Discord interview experiences](https://www.jointaro.com/interviews/companies/discord/), read 2026-12-13 (listing; individual pages returned HTTP 429, so snippets only): a staff software engineer report dated 1 June 2023 (no offer) and a senior software engineer report dated 1 June 2025 (no offer), both mentioning the take-home; dates come from the report titles. The task names (chat server over telnet, collaborative-editing to-do API, emotes design) are from search snippets of these and similar reports
- [Discord blog: how to prepare for your Discord interview, dated 6 September 2023](https://discord.com/blog/how-to-prepare-for-your-discord-interview), read 2026-12-13 (the page loaded but its article text was not in what we could read, so we cannot say what it says about take-homes)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/discord-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

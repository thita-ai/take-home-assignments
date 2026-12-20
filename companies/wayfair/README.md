---
company: Wayfair
slug: wayfair
reported_format: "Reports describe an at-home coding challenge (48 hours in one report, a day with about 2 hours of effort in another) followed by a live coding round, and a recent report of a HackerRank assessment; Wayfair's own tech blog (14 December 2021) describes a recruiter call, technical screen and a four-session panel, with live coding and no take-home"
time_box: "48 hours window (one report); one day window with about 2 hours of effort (another)"
last_reviewed: 2026-12-13
---

# Wayfair take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/wayfair](https://thita.ai/take-home-assignments/wayfair?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

An order has items with a sku, quantity, and dimensions (volume units). Warehouses have stock per sku and a shipping cost per delivery. Split the order into deliveries.

### Requirements

1. Fulfil each item from warehouses with stock; fail with a reason if total stock is short.
2. Minimise the number of deliveries; break ties by lower total shipping cost.
3. A delivery from one warehouse has a volume limit; exceeding it starts another delivery from that warehouse.
4. Output deliveries with warehouse, items and cost.
5. Deterministic: ties break by warehouse id.
6. Tests: a single-warehouse order, a split across warehouses, an item too large for one delivery, a short stock case.

### Stretch goals

- An exact search for tiny inputs and a greedy for larger, with a test that shows where greedy is worse.
- Reserve stock so two orders cannot take the same units.
- Explain the complexity.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Constraints and deterministic ties |
| Working first | A simple solution before an optimised one |
| Testing | Written and run, by the official criteria |
| Communication | Notes on ambiguity and assumptions |

### Time box

Two hours, in line with the reported guidance for the at-home challenge.

### How to submit to yourself

Write down assumptions you made where the statement was ambiguous. The official post says reviewers look at how you handle ambiguity.

## How to stand out

1. Follow the official advice: get a working solution first, then improve it.
2. Break the code into small functions and add tests, as the official page says.
3. Think aloud and ask clarifying questions; communication is graded.
4. Respect the time guidance; one reviewer says the task was meant to take about two hours despite a longer window.
5. For the panel, prepare each session: coding, app architecture and data modelling, system design, leadership.
6. Prepare project stories that explain context, your role, outcomes and lessons, as the post suggests.
7. If it is a HackerRank assessment, practise LeetCode-medium problems under time.

## What candidates report

Wayfair is the online home goods retailer, with large engineering teams in Boston and elsewhere. It describes its process on an official tech blog, and candidate reviews add a take-home or an online assessment, depending on year and role.

| | |
|---|---|
| Roles | Software engineers at several levels |
| Stack | Language of your choice in coding sessions (official) |
| Time box | A 48-hour window to complete an at-home challenge (one report); one day, spend at most about two hours (another) |
| Deliverable | An at-home coding challenge, then a live coding session; or a HackerRank assessment (2026 report) |
| How it is graded | Official: coding style, handling requirements and ambiguity, speed, testing and communication |

**What recurs.** A recruiter call, a technical assessment, then a panel of four sessions: coding, app architecture and data modelling, system design, and team building and leadership. The official post says feedback is written against rubrics and an internal review decides the offer.

**What is a single report.** The 48-hour at-home challenge followed by a live coding round; a "pretty easy" challenge to be done within a day while spending about two hours; a 2026 report of a game-style HackerRank assessment like LeetCode mediums; a report that standard algorithm questions were passed based on speed.

**What we could not find.** The take-home prompts, and any official mention of a take-home. The official post is from December 2021 (more than two years old).

### Sources

- [Wayfair tech blog: interview process for software engineers](https://www.aboutwayfair.com/careers/tech-blog/commencing-your-technology-journey-at-wayfair-the-interview-process-for-software-engineers), dated 14 December 2021 (Mike Isman), read 2026-12-13 (page opened): stages, the four panel sessions, live coding in a HackerRank playground or on a whiteboard, language of your choice, what reviewers look at; no take-home mentioned
- [Glassdoor interview reviews for Wayfair](https://www.glassdoor.com/Interview/Wayfair-Interview-E134525.htm), software engineer, seen via search, read 2026-12-13 (pages not opened, review-specific IDs dropped; review dates roughly 2016 to 2026, the HackerRank mention is 2026): 48-hour at-home challenge, one-day window with about two hours of effort, sample questions

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/wayfair-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

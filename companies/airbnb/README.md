---
company: Airbnb
slug: airbnb
reported_format: "Varies by role: one May 2022 Blind thread (senior engineer) offers an optional take-home, a toy app in a 72-hour window averaging about 3 hours, as an alternative to a phone screen; data take-homes (2017 post, an undated 48-hour review); a 2026 prep guide describes engineering as live coding with no take-home"
time_box: "72-hour window, about 3 hours of effort per the recruiter, 3 to 10 per an Airbnb-tagged commenter (May 2022); a 48-hour window for a data task (undated review)"
last_reviewed: 2026-12-13
---

# Airbnb take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/airbnb](https://thita.ai/take-home-assignments/airbnb?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small library that answers "which listings can I book for these dates, and what would each cost?"

A listing has an id, a nightly base price in whole cents, a cleaning fee in cents, a minimum number of nights, a maximum guest count and a set of blocked dates
(already booked or closed by the host). Some listings have per-date price overrides (for example a weekend price). A search gives a check-in date, a check-out date and a guest count. The
check-out night is not charged.

### Requirements

1. `search(listings, check_in, check_out, guests)` returns the listings that are free on every night, meet the minimum stay and fit the guests.
2. `quote(listing, check_in, check_out)` returns nightly line items, the cleaning fee and a total, all in integer cents.
3. Results sort by total price, then by listing id for ties.
4. Invalid input (check-out not after check-in, zero guests) raises a clear error.
5. Unit tests that cover a stay ending on a blocked date, a stay starting on one, and a one-night stay below a minimum of two.

### Stretch goals

- Add a booking function that blocks the dates and rejects a second overlapping booking.
- Support a length-of-stay discount (for example a weekly rate) as a rule object, not a special case.
- Return the nearest alternative dates when nothing matches.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Half-open date ranges handled; overrides applied per night |
| Money | Integer cents throughout, no float arithmetic |
| Design | Search and pricing separated; rules easy to extend |
| Tests | Boundary dates, overrides, minimum stay, empty results |
| Communication | A README that states each assumption |

### Time box

Four hours. If you only have two, do requirements 1 to 3 with tests and list the rest as follow-ups.

### How to submit to yourself

Write three searches you can verify by hand on a calendar, then check that your code agrees. Then ask a friend to add a cleaning-fee rule without reading your search code.

## How to stand out

1. Ask which option you are being offered before you pick. If a take-home is one of several screens, say why you chose it.
2. Treat date ranges as half-open and say so in the README. Boundary bugs are the classic failure in booking code.
3. Keep money in integers and show one test where float arithmetic would have been off.
4. Separate availability from pricing so each can change independently.
5. Write down the product assumptions (who pays the cleaning fee on a one-night stay, how overrides interact with discounts) instead of guessing quietly.
6. If the role is data or machine learning, plan for the presentation: a clear question, a method, a limitation and a next step.
7. Submit early enough that you could still fix a mistake inside the window you were given.

## What candidates report

Airbnb's engineering loop is mostly described as live coding and design rounds. A take-home appears in a few anonymous reports, and it looks role-dependent.
We found no official description and no recent software-engineer report that lays out the task itself.

| | |
|---|---|
| Roles | Senior software engineer (one thread), data science and machine learning (others) |
| Stack | Not stated |
| Time box | One May 2022 thread: a 72-hour window, about 3 hours of effort per the recruiter, 3 to 10 per a commenter; one undated Glassdoor review: 48 hours for a data task |
| Deliverable | Software roles: not described. Data roles: an analysis of marketplace data. Machine learning roles: a take-home followed by a presentation at the onsite, per the aced.io guide |
| How it is graded | Not stated in what we saw |

**What recurs.** A choice of screens for at least one senior candidate: a phone coding interview, a take-home, or a review of side projects. After that, commenters say an onsite with algorithmic and design rounds still follows.

**What is a single report.** The 72-hour window comes from one Blind thread of May 2022. The 48-hour data task and the rejection that followed come from one review. Several other reviews describe only recruiter calls, technical interviews and system design, with no take-home.

**What we could not find.** The content of any software-engineering take-home. If a recruiter offers you one, ask what the deliverable is, what language is allowed and how it will be reviewed.

### Sources

- [Blind: Airbnb pre-onsite, 3 options to choose](https://www.teamblind.com/post/airbnb-pre-onsite-3-options-to-choose-kpjqgvvf), posted 10 May 2022, read 2026-12-13 (page loaded): a senior software engineer candidate says the recruiter offered a 45-minute phone coding interview, a take-home with a 72-hour window that the recruiter said averages about 3 hours, or a 1-hour demo of existing side-project code. A commenter tagged as an Airbnb employee (11 May 2022) describes the take-home as a small "toy app" with a core problem, 3 to 10 non-contiguous hours, judged on correctness and efficiency, not speed. Over four years old
- [Blind: Airbnb data science homework assignment](https://www.teamblind.com/post/airbnb-is-making-me-do-a-homework-assignment-for-their-data-science-interview-tt-wahocbwa), posted 22 April 2017, read 2026-12-13 (page loaded): a take-home exists for the data science interview; the poster found the data uninspiring and the prompt poorly written. Nearly ten years old
- [aced.io (formerly Exponent): Airbnb interview process](https://www.aced.io/blog/airbnb-interview-process), marked "last updated 2 months ago", footer 2026, no exact date, read 2026-12-13 (page loaded; the old tryexponent.com URL redirects here): says many roles include take-homes, with data scientists and machine learning candidates presenting theirs; describes engineering roles as live coding and system design with no take-home
- [Glassdoor interview listing for Airbnb, Glassdoor](https://www.glassdoor.com/Interview/Airbnb-Interview-Questions-E391850.htm), seen via search 2026-12-13 (listing and review pages did not load for us, review dates unconfirmed): one review mentions a 48-hour data task and a rejection; others describe recruiter calls, technical interviews and system design without a take-home; the Android engineer reviews describe a process without a take-home

The only software-engineer take-home source is the May 2022 Blind thread, which is more than four years old and covers one senior candidate. The current aced.io page describes engineering roles without a take-home.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/airbnb-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

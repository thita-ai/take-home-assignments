---
company: Square
slug: square
reported_format: "Mixed: a first-stage choice between a take-home assessment and a one-hour live programming interview in one report, a take-home extended in a virtual onsite, and long-standing pair-programming interviews described on Square's engineering blog"
time_box: "Not stated for the take-home; pairing sessions are reported as about an hour each"
last_reviewed: 2026-12-13
---

# Square take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/square](https://thita.ai/take-home-assignments/square?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A salon has staff members, each with working hours per weekday and the services they can perform. Services have a duration and a buffer (minutes of cleanup after the appointment). Build the booking logic.

### Requirements

1. `available_slots(service, day)` returns start times (15-minute grid) at which at least one qualified staff member is free for the duration plus buffer, within their working hours.
2. `book(customer, service, start, staff=None)` assigns the qualified free staff member with the fewest bookings that day (ties by staff id), or the requested one; it fails if nobody is free.
3. Time ranges are half open: an appointment may start exactly when the previous one's buffer ends.
4. `cancel(booking_id, now)` frees the slot; cancelling within 24 hours of the start marks the cancellation as late (injected clock, no sleeping).
5. `reschedule(booking_id, new_start)` is all or nothing: if the new slot is not free the original booking stays.
6. Tests: buffer boundary to the minute, two staff sharing a busy hour, a booking outside working hours, a failed reschedule leaving the old booking, a late cancellation.

### Stretch goals

- A waitlist that offers a freed slot to the first waiting customer.
- Blocked-out time (a break or day off) per staff member.
- Weekly recurring bookings that skip the conflicting weeks and report them.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Half-open intervals, buffers, working hours |
| Behaviour | Fair assignment rule stated and tested |
| Design | Small types, pure availability function, no hidden state |
| Pairing readiness | Code simple enough to extend live |

### Time box

Two hours for the core, three with stretch goals. Practise changing it live: ask a friend for a new rule and add it in twenty minutes.

### How to submit to yourself

Run the tests on a clean checkout, then add a short note on the boundary and tie-break rules you chose and why.

## How to stand out

1. Prepare for pairing: Square's own posts treat the session as working with an engineer, so talk through your thinking and ask questions.
2. Set up your editor and a test runner beforehand; Square's 2013 post says candidates start by setting up their own environment.
3. Practical beats clever. A third-party guide (undated, 2023 conversations) says questions are not LeetCode-style, so spend practice time on realistic problems like money, schedules and inventories.
4. If you pick a take-home, assume it will be extended; leave seams that make a new requirement easy.
5. Be explicit about boundaries and rounding: half-open time ranges, integer cents, and say why.
6. Write tests first for the awkward cases, then show them to your pairing partner.
7. Confirm the format with the recruiter: reports from different years disagree.

## What candidates report

Square is the seller-side business of Block, Inc.: point of sale, payments, invoices, payroll and banking for merchants. For the company-wide loop and Cash App, see [block](../block/README.md). This page is about Square engineering as candidates and Square's own writers describe it.

| | |
|---|---|
| Roles | Software engineers; reports span several teams and years |
| Stack | Not stated |
| Time box | Not stated for the take-home |
| Deliverable | A take-home, later extended live, or pairing on a shared problem |
| How it is graded | Practical coding rather than puzzle questions, per a third-party guide; Square's blog (2011 to 2015) stresses working alongside an engineer |

**What recurs.** Pairing. Square's engineering blog has posts from 2011, 2013 and 2015 explaining why it pairs in interviews and how to prepare. A review described as 2024 says the first stage lets you choose between a take-home and a 60-minute live programming interview, and that a take-home may be extended in a later round.

**What is a single report.** The choice of stages in the Phoenix review; a New York review with a take-home followed by hands-on coding and system design; a third-party guide listing two one-hour coding rounds and a one-hour system design round, based on 2023 conversations.

**What we could not find.** The take-home prompt, its time box, or a stack. The pairing posts are 11 to 15 years old and may describe older loops.

### Sources

- [Square Engineering: Ace the Square pairing interview](https://developer.squareup.com/blog/ace-the-square-pairing-interview/), published 14 December 2015, read 2026-12-13 (page opened): under an hour per pairing, own tools, toy algorithmic problems, evaluation criteria
- [Square Engineering: Why we pair interview](https://developer.squareup.com/blog/why-we-pair-interview/), published 5 October 2011, read 2026-12-13 (page opened): rationale for pairing instead of whiteboards
- [Square Engineering: Pair Programming Interviews](https://developer.squareup.com/blog/pair-programming-interviews/), published 11 September 2013, read 2026-12-13 (page opened): own environment setup, three pairing sessions with different engineers
- [Glassdoor interview reviews for Square](https://www.glassdoor.com/Interview/Square-Interview-E6548557.htm), software engineer, seen via search, read 2026-12-13 (page not opened, review-specific ID dropped; one review described as 2024, Phoenix): first-stage choice between take-home and live coding
- [Glassdoor interview reviews for Block](https://www.glassdoor.com/Interview/Block-Interview-E422050.htm), seen via search, read 2026-12-13 (page not opened, review-specific ID dropped, date unknown): take-home then extension interview
- [interviewing.io: Block/Square interview guide](https://interviewing.io/block-interview-questions), no publication date shown (says it draws on 2023 conversations), read 2026-12-13 (page opened): 30-minute recruiter call, one-hour phone screen, onsite of two one-hour coding rounds, system design, leadership (L6+) and hiring manager; practical questions such as splitting a bill; no take-home mentioned

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/square-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

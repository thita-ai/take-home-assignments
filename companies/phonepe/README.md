---
company: PhonePe
slug: phonepe
reported_format: "Machine-coding assignment (to-do list, wallet, vehicle rental and similar) built in 1.5 to 2 hours or so, then a 15 to 60 minute discussion of the submission"
time_box: "About 90 minutes in several reports"
last_reviewed: 2026-12-13
---

# PhonePe take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/phonepe](https://thita.ai/take-home-assignments/phonepe?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory "standing instructions" service: a user can register a rule such as "pay 500 rupees from my wallet to merchant M on the 5th of every month". A scheduler
call, `run_due(date)`, executes every instruction due on that date, in a deterministic order, and records a result for each.

Facts to model:

- Wallet balances in paise, integers only. Instructions have a day of month (1 to 28), an amount, a payee and an optional end date.
- An instruction that fails for lack of funds is retried once on the next day, then marked failed with a reason.
- `run_due` is idempotent per date: calling it twice for the same date does not charge twice.
- A user can pause, resume and cancel an instruction.

### Requirements

1. Entities with clear responsibilities: wallet, instruction, execution record, scheduler.
2. Methods: `register`, `pause`, `resume`, `cancel`, `run_due`, `history(user)`.
3. Working driver with at least three scenarios and eight unit tests.
4. A one-page design note listing patterns you used and why, and one you decided not to use.

### Stretch goals

- Add a retry policy as a pluggable strategy.
- Support instructions on the last day of the month.
- Discuss, in the note, how you would shard this across many users.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Working code | Scenarios run end to end, money never goes negative |
| Design | Small classes, no wallet logic inside the scheduler |
| Idempotency | A second run for the same date changes nothing |
| Edge cases | Paused, ended, insufficient funds, unknown payee |
| Discussion | The note explains trade-offs honestly |

### Time box

Ninety minutes of build time, then thirty minutes explaining it to a friend, mirroring the reported shape.

### How to submit to yourself

Run the tests, then explain the design aloud for 30 minutes, including which function you would optimise first and why.

## How to stand out

1. Treat the discussion as half the exercise; reports describe 30 to 60 minutes of questions about your code.
2. Keep functions modular and names specific; reviewers reportedly watch for it.
3. Use a design pattern only when it solves something you can name.
4. Write edge-case tests before the discussion so you can show them.
5. Know your brute-force parts. One report says the interviewer picked functions and asked for improvements.
6. Do not rely on AI tools if the instructions say not to, and be able to explain every line.
7. Say what changes at scale, such as concurrency on wallet balances.

## What candidates report

PhonePe candidates describe something between a take-home and a live exercise: a machine-coding assignment you receive as a link, build in about 90 minutes, and then discuss
with an interviewer. The reports are anonymous and span roles and years. We found no official description.

| | |
|---|---|
| Roles | SDE-2 backend, software engineer with 3 years of experience, Android SDE, SDE-2 |
| Stack | Not fixed in the reports; one Android report describes a small e-commerce app |
| Time box | About 90 minutes of coding in three 2025 accounts (one a CodeSignal task); 1.5 hours in another; one 120-minute redo round |
| Deliverable | A working application with clean low-level design, then a conversation about it |
| How it is graded | Unknown. Reports stress modular code, naming, design patterns where they fit, edge cases and scalability |

**What recurs.** A to-do list application (twice), a simplified wallet with top-ups and transfers between users, a vehicle rental system, a product-search backend and a
BookMyShow-style booking system. After submission, a discussion of 15 to 60 minutes covers design choices, edge cases, trade-offs and optimisation. One account says there was no camera or screen
monitoring but that AI tools were not to be used.

**What is a single report.** The no-monitoring and no-AI note is from one SDE-2 account. The vehicle rental, product search and booking prompts each come from one account. The Android e-commerce app is one account.

### Sources

- [PhonePe SDE-2 Backend interview experience, 4 rounds, Take U Forward](https://takeuforward.org/community/interview-experiences/phonepe-sde-2-backend-interview-experience-4-rounds), undated (page shows "2 months ago"), read 2026-12-13 (page loaded): to-do list received by link, no time limit stated, 45 to 60 minute discussion afterwards, no camera or screen monitoring, AI tools explicitly not allowed
- [PhonePe Software Engineer interview experience, 3 years of experience, Take U Forward](https://takeuforward.org/community/interview-experiences/phonepe-software-engineer-interview-experience-3-years-experience), undated (page shows "2 months ago"), read 2026-12-13 (page loaded): simplified wallet with add-money and user-to-user transactions, 1.5 hours of coding then a 30-minute code review
- [Interview Experience 174, PhonePe SDE2, Roundz](https://roundz.substack.com/p/interview-experience-174-phonepe-sde2), 30 August 2025, read 2026-12-13 (page loaded): to-do list (add, update, remove, analytics) as a 90-minute CodeSignal challenge, then a 30-minute face-to-face discussion
- [Interview Experience 130, PhonePe SDE2, Roundz](https://roundz.substack.com/p/interview-experience-130-phonepe-sde2), 15 July 2025, read 2026-12-13 (page loaded): e-commerce product-search backend with sponsored results, 90 minutes of coding plus a 15-minute code review; extensibility and modularity mattered more than search optimisation
- [Interview Experience 101, PhonePe SDE2, Roundz](https://roundz.substack.com/p/interview-experience-101-phonepe-sde2), 14 June 2025, read 2026-12-13 (page loaded): vehicle rental system in round 1 and a 120-minute redo building a BookMyShow-style booking system
- PhonePe SDE (Android) interview experience, Lets Code, undated ([link](https://www.lets-code.co.in/interview-experience/phonepe-sde-(android)/6917137c1bde4aa8817070c3/)), seen via search 2026-12-13, not read: small e-commerce app, time-limited

All sources are anonymous third-party write-ups; none is from PhonePe. The most recent are from mid-2025, within two years, and several state the time box.

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/phonepe-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

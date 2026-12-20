---
company: Goldman Sachs
slug: goldman-sachs
reported_format: "No take-home found; Goldman's official process uses a timed HackerRank assessment (programming, or programming and math) followed by a recorded video interview"
time_box: "about 120 minutes for programming, about 60 minutes for math (official guide, snippet)"
last_reviewed: 2026-12-13
---

# Goldman Sachs take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/goldman-sachs](https://thita.ai/take-home-assignments/goldman-sachs?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Practise a two-problem, 90-minute set. Problem one: given a list of trades `(timestamp, symbol, quantity, price)` return, for each symbol, the volume-weighted average price in each non-overlapping window of `w` seconds. Problem two: given an order book as lists of bid and ask prices with quantities, return the best bid, best ask and spread after matching any crossing orders. You choose the language.

### Requirements

1. Write correct, tested solutions for both problems with at most 90 minutes on the clock.
2. State the complexity of each solution in a comment and justify it in `NOTES.md`.
3. Handle empty input, a single trade, equal timestamps and an order book that crosses on several levels.
4. Use integer arithmetic for prices (cents) and say why.
5. After the timed block, spend 30 minutes writing what you would change with more time.

### Stretch goals

- Do problem one in a single pass with constant memory per symbol.
- Add a randomised test against a naive recomputation.
- Solve problem two with a heap and compare to a sorted list approach.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Both problems pass your tests including edge cases |
| Efficiency | Complexity matches the input sizes you state |
| Tests | Edge cases listed above plus a randomised check |
| Communication | Brief notes written after the timed part |

### Time box

Ninety minutes timed, then thirty minutes of notes.

### How to submit to yourself

There is no starter, since the reported assessment is platform-based. Set a timer, write your own tests afterwards. Self-check list:

- a window containing no trades produces no entry rather than a division by zero;
- two trades with equal timestamps fall in the same window;
- an order book where one bid crosses three asks ends with the right remaining quantities;
- your notes include time spent per problem.

## How to stand out

1. Practise on the real platform's sample test; Goldman's guide points to HackerRank and the interface matters.
2. Choose the programming or programming plus math track on purpose, according to your strengths.
3. Time-box. In two-hour tests the common failure is spending most of it on the first problem.
4. Check edge cases before submitting: empty, one element, duplicates, maximum size.
5. Prepare for the recorded video interview: practise answering a question to a camera in two minutes.
6. Learn the language you will use well enough to write without looking up syntax.
7. Do not look for leaked questions; practise patterns and speed instead.

## What candidates report

We found no take-home assignment for Goldman Sachs engineers. The documented first technical step is a timed, auto-graded HackerRank assessment, which Goldman describes itself (we could not load that official page when re-checking on 2026-12-13, it returned an access error and rely on the earlier search snippet). The practice assignment is a generic timed-test set and is labelled as such.

| | |
|---|---|
| Roles | Engineering analyst and intern applicants (official guide); software engineers in reports |
| Stack | Languages offered include C, C++, Java, JavaScript, Python and Scala (official guide, snippet) |
| Time box | About 120 minutes programming and about 60 minutes math (official guide) |
| Deliverable | Auto-graded code submissions, then a recorded video interview if you do well |
| How it is graded | Auto-graded on test cases; the video stage is reviewed by people (official guide) |

**Official.** Goldman Sachs publishes a guide to its HackerRank assessment. According to the search snippet of that page, applicants choose between a programming assessment and a programming plus math assessment, the programming one takes about 120 minutes and the math one about 60, a set of languages is supported, and strong performers may be invited to a recorded video interview.

**Anecdotal.** Glassdoor and 1point3acres reviews describe two problems in about 90 minutes, some at LeetCode-easy level, some medium, and some 2026 reports of CoderPad instead of HackerRank. A third-party site calls it among the hardest on Wall Street; that is an unverified opinion from a commercial source. No take-home.

### Sources

- [Guide to HackerRank (Goldman Sachs Careers)](https://www.goldmansachs.com/careers/blog/guide-to-hackerrank), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): official description of the assessment
- [Goldman Sachs 2026 SDE intern online assessment (DEV Community)](https://dev.to/net_programhelp_e160eef28/goldman-sachs-2026-sde-intern-oa-experience-hackerrank-coding-logic-test-breakdown-4g78), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): a candidate's account of the OA
- [Goldman Sachs interview guide 2026 (TechInterview)](https://www.techinterview.org/companies/goldman-sachs/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): third-party engineer and strats process outline
- [Glassdoor interview listing for Goldman Sachs, Glassdoor](https://www.glassdoor.com/Interview/Goldman-Sachs-Interview-E2800.htm), seen via search 2026-12-13 (listing and review pages not opened, so claims come from search snippets; review dates not shown): anonymous reports of the HackerRank assessment and later rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/goldman-sachs-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

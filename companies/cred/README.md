---
company: CRED
slug: cred
reported_format: "Take-home assignment (reported as 24 hours, codebase or design document), then DSA, a machine coding round and a system design plus managerial round"
time_box: "24 hours for the take-home; machine coding about 2.5 hours (one blog)"
last_reviewed: 2026-12-13
---

# CRED take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/cred](https://thita.ai/take-home-assignments/cred?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a configurable Tic-Tac-Toe-style game engine: board size n by n, k in a row to win, p players, and a pluggable move source (human or a simple bot). The engine only knows rules, not input or display. Use any language, in about 2.5 hours, and expect to extend it in a review.

### Requirements

1. `Game(n, k, players)` with `play(player, row, col)` returning the new state: ongoing, win by player, or draw.
2. Detect wins in rows, columns and both diagonals for any n and k, in time proportional to k per move, not n squared.
3. Reject out-of-turn, out-of-board and occupied moves with distinct errors.
4. A `MoveSource` interface with a random bot and a scripted bot for tests.
5. README with a class diagram, assumptions and one extension you would add if asked live.

### Stretch goals

- Add undo of the last move.
- Add a rule variant (wrap-around board) through a strategy interface.
- Add a simple minimax bot for 3 by 3 and measure its time.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Win detection for all lines and sizes; error handling |
| Design | Rules, state and move sources separated; easy to extend |
| Tests | Draw, win on the last cell, diagonal in a large board |
| Communication | Diagram and answer ready for a live extension |

### Time box

Two and a half hours, the machine coding length one blog reports.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- a 5 by 5 board with k of 4 detects a diagonal win starting off-centre;
- a full board with no winner reports a draw;
- an out-of-turn move changes nothing;
- the bot can be replaced by a scripted source without editing the engine;
- one move costs work proportional to k.

## How to stand out

1. Ask whether your take-home is a codebase or a design document. Reports conflict, and the preparation is different.
2. Treat the 24-hour window as a deadline and say in the notes how many hours you spent.
3. For machine coding, spend the first fifteen minutes on entities and interfaces. A reported round is only about 2.5 hours and is described as hard.
4. Make the code easy to extend; reviewers reportedly add requirements during the review.
5. Add tests as you go. A working feature without a test reads as unfinished.
6. Practise reported topics: a game with configurable constraints, a debounced search box, a key-value cache, notifications with whitelisting.
7. Prepare for the system design round with the head of engineering by explaining your take-home's scaling story.

## What candidates report

Several reports describe CRED's loop as starting with a take-home that you return within 24 hours, followed by DSA, machine coding and design rounds. Sources disagree on whether the take-home is a codebase or a design document, so we say why.

| | |
|---|---|
| Roles | Backend engineer, SDE-1, SDE-2 |
| Stack | Your choice for the take-home; machine coding reportedly on HackerRank in one 2022 account |
| Time box | 24 hours to return the take-home; about 2.5 hours for machine coding (one blog) |
| Deliverable | Full codebase (one blog) or a design document (a December 2025 SDE-2 report) |
| How it is graded | Not published; reports say the machine coding round is hard |

**What recurs.** A career-prep blog describes four rounds: a take-home, DSA and puzzles, machine coding (LLD) and a system design plus managerial round with the head of engineering. A December 2025 SDE-1 report lists a machine coding round first.

**What conflicts.** The blog says the take-home is a codebase that is medium difficulty with 24 hours to submit; a December 2025 SDE-2 report, ending in rejection, says the take-home was a design document. Reported machine coding tasks include a Snake and Ladder game with configurable constraints, a search box with real-time suggestions using a provided API and debouncing, a key-value caching system and an email notification system with whitelisting.

### Sources

- [Top CRED interview questions for SDE role (GUVI)](https://www.guvi.in/blog/top-5-cred-interview-questions-for-sde-role/), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): four-round outline and timings
- [LeetCode Discuss posts for CRED](https://leetcode.com/discuss/interview-experience?query=CRED), seen via search snippets 2026-12-13; the search page is linked, not the individual posts, and none was re-opened. Posts reported: (1) SDE-2 interview experience at CRED, Dec 2025 (2025): take-home as a design document; (2) CRED interview experience SDE-1 (undated): machine coding first
- [Glassdoor interview reviews for CRED](https://www.glassdoor.co.uk/Interview/CRED-Interview-E3050300.htm), seen via search snippets 2026-12-13, individual reviews undated: candidate accounts

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/cred-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

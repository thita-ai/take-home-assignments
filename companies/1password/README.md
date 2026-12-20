---
company: 1Password
slug: 1password
reported_format: "Anonymous Glassdoor reviews describe a recruiter screen, hiring manager interview, then a take-home (one report: 48-hour deadline, estimated 2-4 hours) discussed in later interviews; official blog gives values guidance only"
time_box: "Reported: take-home estimated at 2-4 hours that may take longer, with one 48-hour deadline; varies by role"
last_reviewed: 2026-12-13
---

# 1Password take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/1password](https://thita.ai/take-home-assignments/1password?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a vault access resolver. Users belong to groups. Vaults are shared with users or groups at a permission level (`view`, `edit`, `manage`). A user can reach a vault directly and through several groups, and the highest level wins, unless a vault has an explicit `deny` for that user, which wins over everything. Given the data, answer: what can this user do in this vault, and why?

### Requirements

1. `resolve(user, vault)` returns the effective level and an explanation listing every grant that contributed.
2. Groups can nest (a group can be a member of another group). Cycles must not hang the program.
3. `deny` for a user or for one of their groups overrides grants. Decide, and document, whether a user-level grant beats a group-level deny; add a test for your decision.
4. `who_can(vault, level)` lists every user at or above that level.
5. Input is validated at load time: unknown ids, bad levels and duplicate grants raise clear errors.
6. Nothing sensitive is printed in error messages: show ids, never vault item contents (there are none here, but write the habit).
7. A one-page `DESIGN.md` covering caching and what changes if groups reach 100,000 members.

### Stretch goals

- Time-limited grants that expire.
- An incremental update: adding a user to a group refreshes only the affected answers.
- A property test comparing `who_can` to `resolve` for random data.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Nesting, cycles and deny precedence are right |
| Explainability | Every answer says which grant decided it |
| Security thinking | Deny-by-default, no leakage in errors, documented precedence |
| Tests | Cycle, deny, duplicate grant and unknown id covered |
| Design note | Honest about scale and a clear next step |

### Time box

Four hours, which sits at the low end of the 2-4 hour estimate one candidate reported; stop at four and say what is missing.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`.

## How to stand out

1. Read the January 2026 blog post and map two of your own stories to its behaviours, especially ownership and growth mindset.
2. Treat the take-home as the job: handle failure, validation and tests as you would for a security product.
3. Write a short README with how to run it, your assumptions and what you left out; reviewers talk about the take-home afterwards.
4. Be ready for questions on your submission, including end-to-end testing, since one review reports exactly that.
5. Time-box and say so. If an estimate of a few hours is tight, state what you cut and why.
6. Prepare a system diagram you can talk about in depth, as one senior review mentions being asked to bring one.
7. Be honest about how you use AI tools; the blog invites that conversation.

## What candidates report

1Password does not publish its engineering interview steps. What exists is a January 2026 company blog post on what it values, plus a spread of anonymous Glassdoor reviews. The reviews mention a take-home often enough to prepare for one, but they differ by role and year, so this page labels what is solid and what is a single report.

| | |
|---|---|
| Roles | Software developers, senior engineers, build engineers; some roles (a TPM, per one review) are not technical at all |
| Stack | Unknown; one Build Engineer report mentions questions on Node.js applications and npm |
| Time box | One review says the take-home was estimated at 2-4 hours but may need more; another reports a 48-hour deadline |
| Deliverable | One review mentions building an API for posting and fetching account events; one mentions end-to-end testing questions about the take-home |
| How it is graded | Unknown for the take-home; the official blog lists behaviours it listens for in interviews |

The common pattern in reviews is a recruiter screen, a hiring manager interview, a take-home, then one or more interviews, which can include a code-review-style conversation and a system design interview for senior candidates. One candidate preferred that the take-home resembled real work, not algorithm puzzles. Others described mostly behavioural loops. Timelines run from days to several weeks, depending on the review.

The official post, by a 1Password recruiter and dated 21 January 2026, frames interviews around five behaviours: take full ownership, proactively contribute, practise a growth mindset, be adaptable and resilient, and collaborate effectively. It says the company does not expect perfection and listens for curiosity and openness to feedback. It also invites you to talk about how you use AI tools to work more efficiently. It says nothing about a take-home format.

### Sources

- [How to interview with confidence at 1Password, 1Password blog](https://1password.com/blog/how-to-interview-with-confidence-at-1password), published 2026-01-21, read 2026-12-13: five behaviours, growth mindset, AI tool talking point
- [Glassdoor interview listing for 1Password, Glassdoor](https://www.glassdoor.com/Interview/1Password-Interview-Questions-E2984143.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): 48-hour take-home deadline, then two one-hour interviews; take-home close to real work, 2-4 hour estimate (Full Stack Developer reviews); events API task, system diagram discussion (Senior Software Engineer reviews)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/1password-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

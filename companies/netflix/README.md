---
company: Netflix
slug: netflix
reported_format: "Team-dependent: some teams reportedly use a take-home instead of a live coding screen; one candidate describes about a week with changing requirements"
time_box: "About a week (one report); otherwise unknown"
last_reviewed: 2026-12-13
---

# Netflix take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/netflix](https://thita.ai/take-home-assignments/netflix?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/playback.py` turns playback start and stop events into watch seconds per title. The baseline pairs each start with the next stop for the same user and title. Midway through, imagine a message from the product owner: sessions can be missing a stop, a second start can arrive before a stop, and a session cannot reasonably be longer than a cap.

### Requirements

1. Keep the baseline tests passing.
2. Handle the change request in a way that your notes can defend: what does a duplicate start mean, and what happens to an unclosed session?
3. Write `NOTES.md` including how you responded to the change: what you had to rewrite and what you did not.

### Stretch goals

- `STRETCH=1 make test`: duplicate starts do not double count, and `watch_seconds(events, max_session=3600)` clips long sessions.
- Add a streaming version that processes events in order without sorting them all.
- Report per-title unique viewers alongside seconds.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Totals right under every rule you chose, and rules written down |
| Design | The change request touched one small place, not everything |
| Tests | Each rule has a test, and tests did not need rewriting wholesale |
| Communication | Notes explain interpretation choices and open questions |

### Time box

Three to four hours here. A real week-long task would give room for the change request; you can simulate one by writing your first version, then reading the stretch tests and adapting.

### How to submit to yourself

```
cd companies/netflix/starter
make test
STRETCH=1 make test
```

## How to stand out

1. Expect requirements to move. Keep decisions in small functions so a change touches one of them.
2. Write your interpretation of ambiguous requirements into the notes before building.
3. Prepare to defend the project in a review conversation: why this structure, what you would change at scale.
4. Keep the scope small and the tests honest; a simple, correct submission beats an overbuilt one.
5. Check whether the invitation offers a choice between a take-home and a live session; one guide says some teams do.
6. Mention the trade-offs and the failure modes you chose not to handle.

## What candidates report

Netflix take-homes are reported by candidates, not described by the company, and reports say the process depends on the team. The sources we found are short, anonymous and, in one case, only a search snippet.

| | |
|---|---|
| Roles | Software engineers; some full-stack and backend or distributed-systems roles (candidate reports) |
| Stack | Not stated in the reports we could read; one search snippet we could not trace mentions a React exercise for full-stack roles |
| Time box | About a week for one candidate (October 2026 interview); others unknown |
| Deliverable | A working project; at least one report says it was reviewed in a later code-review style round |
| How it is graded | Not stated. Some candidates say humans review it; others speculate |

Details that recur: the take-home can replace a live coding screen on some teams (the Aced guide says some teams offer a choice between a take-home and a live session); requirements may move while you work; a later round may ask you to walk through or defend the submission (one Glassdoor review, not confirmed on the page). One Glassdoor snippet describes a prompt to design a tool that evaluates repositories by stars and forks. A June 2024 Blind post from a senior backend candidate on the Ad platforms team presents the take-home as an alternative to LeetCode-style interviews and calls it asymmetric in time investment; a 2022 Blind post from a senior candidate asks what it involves. Outcomes vary: the PracHub report ends in rejection after the third interview. We did not confirm any claim that you can ask for an alternative format.

We did not find any Netflix-published description of its take-home.

### Sources

- [Netflix software engineer interview with a changing take-home scope, PracHub](https://prachub.com/interview-experiences/netflix-software-engineer-interview-with-a-changing-take-home-scope-37562), published 3 December 2026 (interview October 2026), read 2026-12-13: about a week, requirements changed during the task, candidate reached a third interview and was rejected; the task itself is not described
- [What to expect in a Netflix take home assignment, Blind](https://www.teamblind.com/post/what-to-expect-in-a-netflix-take-home-assignment-icozoth6), 25 June 2024, read 2026-12-13: a backend candidate for the Ad platforms team; the take-home is an alternative to LeetCode-style interviews, with complaints about the time investment
- [Netflix take home assignment, Blind](https://www.teamblind.com/post/netflix-take-home-assignment-sjuvprtk), 13 April 2022, read 2026-12-13: a senior candidate asking what the take-home involves (the post asks; it does not describe the task)
- [Netflix software engineer interview guide, Aced (formerly Exponent)](https://www.aced.io/guides/netflix-software-engineer-interview), undated page marked 2026, read 2026-12-13: some teams offer a choice between a take-home and a live session; no format or length given
- [Glassdoor interview reviews for Netflix](https://www.glassdoor.com/Interview/Netflix-Interview-Questions-E11891.htm), software engineer roles, seen via search 2026-12-13, review dates unknown, individual pages not opened: a take-home followed by a code-review style onsite round in one report, and a prompt to design a tool that evaluates repositories by stars and forks

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/netflix-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

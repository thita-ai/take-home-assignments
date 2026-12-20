---
company: Roblox
slug: roblox
reported_format: "Roblox says higher-level roles may get a system design exercise or a role-relevant take-home (company post, Feb 2022); early-career candidates take a coding plus work-simulation assessment (about 2.5 hours, 2025-26 guide)"
time_box: "unknown for take-homes; early-career online assessment about 140 to 145 minutes with a 50-minute coding section (Aced guide, 2025-26); interview sessions of 45 to 60 minutes"
last_reviewed: 2026-12-13
---

# Roblox take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/roblox](https://thita.ai/take-home-assignments/roblox?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the matchmaking core for a small multiplayer game. Players join a queue with a skill rating and a preferred mode. The matchmaker forms lobbies of a fixed size from players whose skill is close, widening the allowed gap the longer a player waits.

### Requirements

1. `join(player, now)`, `leave(player)` and `tick(now)` returning the lobbies formed.
2. A player is in at most one lobby; leaving removes them from the queue.
3. The allowed skill gap starts small and grows with waiting time, with limits you choose and document.
4. Deterministic output for the same input and clock.
5. Tests with a fake clock.

### Stretch goals

- Balance teams within a lobby so total skill is as even as you can make it.
- Add parties of friends who must stay together.
- Describe how you would shard this across servers.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Nobody is in two lobbies; the gap widening is exactly as documented |
| Design | Queue structure chosen for the lookup you actually do, not a scan of everything |
| Tests | Fake clock; tests for leave-during-tick and ties |
| Communication | Notes justify the widening schedule and show the cost of tick |

### Time box

Three to four hours.

### How to submit to yourself

No starter for this one. Write your own `unittest` suite, standard library only, and run it with `python3 -m unittest discover -s tests -v`. Then re-read your notes: could a stranger change the widening schedule without reading all your code?

## How to stand out

1. Ask the recruiter which of the three formats applies to your level: game-based assessment, system design exercise or take-home.
2. For a take-home, pick the data structure for the access pattern and say why.
3. Make behaviour deterministic so reviewers can reproduce your outputs.
4. Keep the project role relevant: a game-platform company will notice if the work reflects real-time constraints.
5. For early-career roles, expect a game-style assessment and do not rely on this page for it.
6. Write a short note on what you would change to scale it.

## What candidates report

Roblox has said in its own words that a take-home project can replace a coding round for more senior roles, but we found no detailed write-up of an actual brief. Early-career candidates reportedly take a game-style assessment on the platform. The rest is sparse anecdote.

| | |
|---|---|
| Roles | Engineers at different levels; entry-level and intern assessments are separate |
| Stack | Unknown for take-homes. Reviews mention an in-memory file system, a frontend traffic light and graph-style coding problems |
| Time box | Unknown for take-homes. Aced's guide reports about 140 to 145 minutes for the early-career online assessment and 45 to 60 minute interview sessions |
| Deliverable | Role-relevant project for senior roles (company statement); coding solutions otherwise |
| How it is graded | Unknown |

**Company statement.** Roblox's own post about interviewing as an engineer says that, typically for higher-level roles, you may be asked to work through a system design exercise or be assigned a take-home project relevant to the role. For entry-level and intern candidates it describes a simulation-style assessment played as a 3D experience on Roblox. Published 18 February 2022; we read the full page on 2026-12-13.

**Aced guide.** It says it draws on 17 candidate reports from 2025 and 2026 and does not mention a take-home. It describes an early-career online assessment (coding plus a work simulation, 50-minute CodeSignal coding section, 140 to 145 minutes in total, 7-day window, from a few shared invitations), and for experienced candidates a recruiter screen, a roughly 60-minute technical screen and a virtual onsite.

**Anecdotal.** Anonymous Glassdoor reviews (seen only as search snippets) mention a LeetCode-style problem, an in-memory file system and a frontend traffic light. We could not verify dates or roles.

### Sources

- [What it's like to interview at Roblox as an engineer, Roblox newsroom](https://about.roblox.com/newsroom/2022/02/like-interview-roblox-engineer), published 2022-02-18, read 2026-12-13: take-home or system design for senior roles, game-based assessment for early career
- [Roblox software engineer interview guide, Aced (formerly Exponent)](https://www.tryexponent.com/guides/roblox-software-engineer-interview), updated 2026 per the page, read 2026-12-13: stages, online assessment length, session lengths; no take-home mentioned
- [Glassdoor interview listing, Roblox](https://www.glassdoor.com/Interview/Roblox-Interview-Questions-E242265.htm), undated reviews, seen via search December 2026, read 2026-12-13 (snippet only, page returned 403): coding problems, in-memory file system, frontend traffic light

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/roblox-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Rapido
slug: rapido
reported_format: "No take-home found; reports describe an online coding round, then DSA, OS and DBMS, design and HR rounds"
time_box: "about an hour for a first round with two questions (one 2022 report)"
last_reviewed: 2026-12-13
---

# Rapido take-home assignment

## Practice assignment

*No public take-home has been reported for Rapido; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/rapido](https://thita.ai/take-home-assignments/rapido?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build the matching core of a ride-hailing service: riders request a ride at a location, captains are available at locations, and the service assigns the nearest available captain within a maximum distance. Use any language, in-memory, in about three hours.

### Requirements

1. `add_captain(id, x, y)`, `set_available(id, bool)`, `request(rider_id, x, y)` returning the assigned captain or none.
2. Nearest by Euclidean distance; ties broken by captain id; a captain assigned to one rider is unavailable until `complete(ride_id)`.
3. Make `request` faster than scanning all captains by using a grid index with cell size you choose and justify.
4. Use an injected clock to expire a request that nobody accepts within 30 seconds, releasing the captain.
5. README: complexity, grid choice, and what you would change for ten thousand captains in a city.

### Stretch goals

- Add surge pricing as a pure function of requests per cell in the last minute.
- Support pooling: two riders to one captain if the extra distance is below a threshold.
- Compare grid index against a k-d tree on random data.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Nearest, ties, availability and expiry |
| Design | Index separated from policy |
| Tests | Boundary distance, tie, expiry exactly at timeout |
| Communication | Honest complexity and scaling notes |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- two captains at equal distance: lower id wins;
- a captain exactly at the maximum distance is eligible, one unit beyond is not;
- an assigned captain is not offered to a second rider;
- after the timeout the captain is available again;
- the grid index returns the same answers as a brute-force scan on random data.

## How to stand out

1. Ask which rounds your loop has. Recent SDE detail is sparse and older reports vary.
2. Prepare DSA, OS and DBMS fundamentals: one report lists OS and DBMS questions.
3. For Android roles, prepare Android fundamentals and a design discussion; one review lists an Android round.
4. Practise a design question with a mobility theme, such as pricing for captains or matching.
5. Have a project you can discuss for a video call; one report centres on a project.
6. Be ready for an HR round with questions about motivation and notice period.
7. Keep a record of what you built and measured, as senior loops are described as five rounds.

## What candidates report

We found no public report of a Rapido take-home. SDE candidates describe an online coding round, video technical rounds, a design question and an HR round, with sparse recent detail. Practice assignment is generic.

| | |
|---|---|
| Roles | SDE-1, Android, product engineer and lead professional reports |
| Stack | Android and data structures in some reports; unspecified otherwise |
| Time box | About one hour for a first round with two questions (2022 Bengaluru report) |
| Deliverable | Online code, then live discussion |
| How it is graded | Unknown |

**What is reported.** A January 2022 SDE-1 post describes 3 rounds and 7 coding problems, starting with an easy online coding round, then video rounds including OS and DBMS questions. An April 2022 report has a project-focused video call, a design question about subscription cost for captains and an HR round. A 2022 Bengaluru review has three technical rounds (data structures and algorithms, Android, system design), a behavioural round and an HR round. A 2026 lead professional post describes five rounds over about 28 days.

**Not found.** A take-home, or recent SDE detail.

### Sources

- [Rapido interview experience, Jan 2022 (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/rapido/rapido-interview-experience-by-asmit-papney-jan-2022-exp-0-2-years), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): online coding round and video rounds
- [Rapido interview experience, Apr 2022 (Naukri Code360)](https://www.naukri.com/code360/interview-experiences/rapido/rapido-interview-experience-apr-2022-exp-0-2-years), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): project call and design question
- [LeetCode Discuss posts for Rapido](https://leetcode.com/discuss/interview-experience?query=Rapido), seen via search snippets 2026-12-13, specific post not re-confirmed (review date undated; listing page linked, not the post): five-round loop in 2026 (post: Rapido lead professional interview experience (LeetCode discuss))
- [Glassdoor interview listing for Rapido, Glassdoor](https://www.glassdoor.com/Interview/Rapido-Interview-E1150759.htm), seen via search 2026-12-13 (listing and review pages not opened, so claims come from search snippets; review dates not shown): anonymous reports of the interview rounds

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/rapido-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

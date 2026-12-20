---
company: LinkedIn
slug: linkedin
reported_format: "Mixed and mostly anecdotal: a project completed at home and explained in the interview (one 2022 report), a timed 90-minute Java challenge for a front-end role, a prep site (PracHub, May 2026) that lists an algorithmic take-home stage, and many reports with no take-home at all"
time_box: "A 90-minute challenge is reported for one front-end role; no time box is stated for the home project"
last_reviewed: 2026-12-13
---

# LinkedIn take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/linkedin](https://thita.ai/take-home-assignments/linkedin?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Given a list of members and a list of undirected connections between them, build a small library for a "network" feature.

### Requirements

1. `degree(a, b)` returns 1 for direct connections, 2 for friends-of-friends, 3 for the next ring, and none beyond 3.
2. `mutual(a, b)` returns the sorted list of members connected to both.
3. `suggest(a, k)` returns up to `k` second-degree members ranked by number of mutual connections, then by member id; it never suggests a direct connection or the member.
4. Reject unknown members and self-connections with a clear error.
5. Tests on a graph small enough to draw on paper, including a disconnected member and a member with no connections.

### Stretch goals

- A `feed(a, posts, k)` function that merges the already time-sorted post lists of a member's connections into one newest-first list of at most `k`, without sorting everything.
- A removal function for a connection that keeps `suggest` correct.
- State what changes if the graph has millions of members and does not fit in memory.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Degrees by breadth-first search; ties in `suggest` stable |
| Complexity | You can state the cost of each function |
| Explanation | You can walk a reviewer through a drawn example |
| Tests | Disconnected and isolated members covered |
| Design | Graph storage separate from queries |

### Time box

Three to four hours. Reserve the last 30 minutes to rehearse the walk-through aloud.

### How to submit to yourself

Draw a ten-member graph. Predict the output of each function by hand, then run the code and compare.

## How to stand out

1. If a project is explained in the interview, make it explainable: a README with a diagram of the structure and a worked example.
2. Know the complexity of breadth-first search on your representation and say why you chose it.
3. Use a heap for the merge-k-lists style problem rather than concatenating and sorting; reviewers can see the difference.
4. Handle the boring inputs: empty graph, isolated node, unknown id.
5. For front-end roles, prepare for a timed language-specific test (Java was named in one report) and practise it under a clock.
6. Do not rely on one report; ask your recruiter whether your loop has a take-home and what the time expectation is.
7. Prepare for the other rounds as well, since most reports describe system design and data-structures interviews.

## What candidates report

Most reports of LinkedIn's engineering process describe recruiter screens, technical phone screens and an onsite loop. Take-homes show up occasionally and
look role-dependent. We researched LinkedIn only through third-party pages (Glassdoor, prep sites, Hacker News); we did not open linkedin.com.

| | |
|---|---|
| Roles | Front-end engineer, software engineer, a strategy role (non-engineering) |
| Stack | Java mentioned for the front-end challenge; otherwise not stated |
| Time box | 90 minutes for one challenge, followed by a 45-minute interview; no time box for the home project |
| Deliverable | A coding challenge; a project built at home and explained in the interview (one 2022 Sunnyvale report) |
| How it is graded | Not stated |

**What recurs.** Recruiter call, a technical phone screen of around an hour with coding questions, then an onsite. More recent software engineer reports (a 2025 San Francisco one, and a senior report with five rounds including system design and two data-structures rounds) mention no take-home.

**What is a single report.** The home project explained afterwards, the Java front-end challenge, and an Excel analysis task for a strategy role. The last is not an engineering role.

**What we could not find.** A first-hand description of any LinkedIn engineering take-home. A prep site (PracHub, May 2026) suggests the take-home stage is a set of algorithm problems, which we have not confirmed.

### Sources

- [PracHub: LinkedIn software engineer interview prep](https://prachub.com/interview-prep/linkedin-software-engineer-interview-prep), last updated 23 May 2026, read in full 2026-12-13: lists a take-home project as one of three stages; its practice questions for that stage (dated Sep 2025 to Apr 2026) are algorithmic (DP, mutable range queries). Question-posting dates, not interview dates; prevalence not stated.
- [Glassdoor interview listing for LinkedIn, Glassdoor](https://www.glassdoor.com/Interview/LinkedIn-Front-End-Software-Engineer-Interview-Questions-EI_IE34865.0,8_KO9,36.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): 90-minute Java challenge then a 45-minute interview (front-end software engineer; snippet only, undated); a project completed at home and explained in the interview (software engineer; snippet only; the report describes a 2022 Sunnyvale interview); five rounds with system design and two data-structures rounds (senior software engineer; snippet only, undated)
- [Interview Query: LinkedIn software engineer interview guide](https://www.interviewquery.com/interview-guides/linkedin-software-engineer), undated, read 2026-12-13 (search snippet only): phone screen of about an hour with two coding questions
- [Hacker News: take-home assessments without feedback](https://news.ycombinator.com/item?id=36446770), undated, read 2026-12-13 (search snippet only): general candidate sentiment about take-homes, not specific to LinkedIn

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/linkedin-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Salesforce
slug: salesforce
reported_format: "Official: a HackerRank take-home coding assessment (Part 1 of the technical interview), then a virtual technical loop"
time_box: "set by your invitation; link expires after 7 days once sent; one review reports 3 hours"
last_reviewed: 2026-12-13
---

# Salesforce take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/salesforce](https://thita.ai/take-home-assignments/salesforce?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a command-line task tracker as a small, well-structured program. Users create projects and tasks, assign tasks, change status and list tasks with filters. State is kept in memory behind a repository interface so storage can be swapped. Use any language, in about three hours, and treat it as production code.

### Requirements

1. Entities: `Project`, `Task` (title, assignee, status, priority), `User`. Status moves only along `todo`, `doing`, `done`, with `done` allowed to reopen to `todo`.
2. Operations: create project, add task, assign, change status, list with filter by assignee, status or priority, sorted by priority then creation order.
3. A repository interface with an in-memory implementation; the service layer depends only on the interface.
4. Input validation with specific exceptions; no silent failures.
5. Automated tests for every operation including invalid input, and a README with assumptions.

### Stretch goals

- Add task dependencies and refuse to complete a task whose dependency is not done.
- Add a second repository implementation backed by a JSON file.
- Make `list` efficient for ten thousand tasks and show how you know.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | All operations behave per the spec, including invalid transitions |
| Scale awareness | Listing and filtering do not rescan more than they must; complexity stated |
| Design | Clean separation of entities, service and repository; object-oriented where it helps |
| Code quality and tests | Readable, commented where non-obvious, tested, with assumptions written down |

### Time box

Three hours, matching the one reported figure; check your own invitation.

### How to submit to yourself

There is no starter for this company, because HackerRank lets you choose the language. Write tests in your language's standard framework. Self-check list:

- an illegal status transition raises a specific error and changes nothing;
- listing with two filters returns only matching tasks in priority then creation order;
- swapping the repository for a fake in a test works without editing the service;
- your README lists assumptions, since the official advice is to explain them in the notes.

## How to stand out

1. Try the HackerRank sample test first, as Salesforce advises. The interface is part of the exam.
2. Read the whole problem before coding and write assumptions into the notes area, which the official page recommends.
3. Treat the submission as production code: tests, naming, structure. Those are the stated criteria.
4. Show scale awareness in a sentence: what is the complexity and what would you change at ten times the data.
5. Prefer a clean object-oriented design where it simplifies the problem, since the page says ideally object oriented.
6. Do not use AI assistants during the test; proctoring flags pasted content and the page says not to.
7. If something technical breaks, email your recruiter right away, as the page says.

## What candidates report

Salesforce's own Trailhead training describes a HackerRank take-home assessment as the first technical step for software engineers, followed by a virtual interview loop. The training lists what reviewers examine. The Trailhead page is official and loads, but it shows no publication date and the page has no time limit, so we cannot say it is current within two years; it is also the only primary source.

| | |
|---|---|
| Roles | Software engineers (Trailhead module on software engineer interviews) |
| Stack | Any language HackerRank supports; the company says it is not about mastery of one language |
| Time box | Stated in your invitation; the link expires after seven days and the timer starts when you open it (official) |
| Deliverable | A project uploaded and submitted before time runs out (official) |
| How it is graded | Correctness, scale awareness, design (ideally object-oriented), code quality and testing mindset (official) |

**Official.** Salesforce's Trailhead module says the take-home is delivered on HackerRank by a separate email. The timer starts when you open the link, which expires after seven days. A proctoring mode monitors things like switching tabs and pasting from outside, and you can ask your recruiter to opt out. Reviewers treat the submission as production code and look at correctness, efficiency at scale, design (ideally object oriented), clean and commented code, and automated tests. The advice is to try the sample test, read the whole problem, record assumptions in the notes section, test edge cases and not use AI tools during the test.

**Anecdotal.** One reviewer says the HackerRank version gave three hours to build a functional program with four key features; another describes two easy or medium problems; older reports describe an hour or two or a different platform.

### Sources

- [Ace the technical assessments (Salesforce Trailhead)](https://trailhead.salesforce.com/content/learn/modules/strategies-for-successful-software-engineer-interviews-26/ace-the-technical-assessments), read 2026-12-13: official format, expiry, proctoring and evaluation criteria
- [Glassdoor interview listing for Salesforce, Glassdoor](https://www.glassdoor.com/Interview/Salesforce-Interview-E11159.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): candidate account of a HackerRank take-home; older take-home report

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/salesforce-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

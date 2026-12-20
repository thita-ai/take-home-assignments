---
company: Postman
slug: postman
reported_format: "Take-home as the first stage, then a pair code review, described by a Postman engineering lead (Codegen team, Apr 2026) and in a London senior report (Jan 2026); India reports describe a machine-coding round"
time_box: "4 to 6 hours (third-party guide, 2026; not stated by Postman or in the reviews)"
last_reviewed: 2026-12-13
---

# Postman take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/postman](https://thita.ai/take-home-assignments/postman?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a mini API-collection runner. A collection is a JSON file listing requests (method, URL template, headers, body) with variables like `{{base_url}}` and assertions such as status code and a JSON-path equality. Your runner executes requests against a tiny local test server you also write (standard library `http.server`), substitutes variables, runs assertions and prints a summary. Then, as the onsite extension, add chaining: a later request can use a value extracted from an earlier response.

### Requirements

1. Variable substitution with environments (a dev and a staging set).
2. Assertions on status, a header and one JSON field.
3. Clear output: per request pass or fail with the reason.
4. A test suite using the local server on an ephemeral port.
5. `NOTES.md`: design decisions, and how a second engineer would add a new assertion type.

### Stretch goals

- Request chaining by extracting values from responses.
- Retries with a timeout.
- Parallel execution of independent requests, with deterministic output order.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Substitution and assertions behave as documented |
| Design | New assertion types are a small addition |
| Testing | Real HTTP tests without flakiness |
| Communication | Notes make a review conversation easy |

### Time box

Four hours for the core, plus one hour for the extension an onsite might ask for, which sits inside the 4 to 6 hours the third-party guide gives. That figure is not confirmed by Postman, so follow your own brief.

### How to submit to yourself

Walk a friend through it as a code review on a call, then ask them for a surprise feature.

## How to stand out

1. Expect a code review and an extension; keep the code easy to change.
2. Write a README that lets a reviewer run it in one command, and choose deliberately: Postman's own post says the goal is choices you can talk about.
3. Know HTTP basics: status codes, headers, content types.
4. Postman's post says any tools including AI are fine; be able to explain every line in the pair review.
5. For machine coding, practise building a small realistic system in about an hour.
6. Prepare a whiteboard system design for an API-centred product.
7. Confirm with your recruiter which format your location uses.

## What candidates report

Postman, the API platform, uses a take-home for at least some engineering roles. A post by the lead of Postman's Codegen team (23 April 2026) describes it: you work on your own time with any tools, including AI, then pair with an engineer to review the code together. A January 2026 London review for a senior role adds an onsite where you extend the assignment. Reports from India describe a machine-coding round instead. Confidence is medium: the official post confirms the format for one team, but the time box comes only from a third-party guide, and the other details come from Glassdoor reviews we saw as search snippets.

| | |
|---|---|
| Roles | Engineering roles on the Codegen team (official post); senior software engineer, London (Glassdoor, Jan 2026); software engineer and senior engineer, Bengaluru (machine coding) |
| Stack | Not stated; the third-party guide says the task typically involves API-tooling primitives |
| Time box | 4 to 6 hours per a third-party guide (techinterview.org, April 2026, updated July 2026), which applies it to some senior and staff roles; not confirmed by Postman or any review |
| Deliverable | A take-home done on your own time with any tools including AI, a pair code review of the submission and, in the London report, an onsite where you extend it |
| How it is graded | Postman's post says the goal is not a correct answer but deliberate choices you are ready to talk about; senior candidates are expected to lead the conversation |

The January 2026 London review lists the take-home, a Zoom code review, then an onsite of three sessions: extend the assignment with a feature, whiteboard system design and a behavioural chat with the head of engineering. Its header gives the process length as 12 months, so do not read that as a typical timeline. Bengaluru reports from 2025 describe a machine-coding round built around a real-world example, and a November 2020 Bengaluru review describes four stages of about an hour each with no take-home.

### Sources

- [How to be successful interviewing for big tech (Postman blog, Sagiv Ofek, Codegen team lead)](https://blog.postman.com/how-to-be-successful-interviewing-for-big-tech/), published 2026-04-23, read 2026-12-13: take-home on your own time with any tools including AI, then a pair code review; goal is deliberate choices; senior candidates lead
- [Postman interview guide 2026 (techinterview.org)](https://www.techinterview.org/companies/postman/), published 2026-04-24, updated 2026-07-12, read 2026-12-13: take-home for some senior and staff roles, 4 to 6 hours, API-tooling primitives; third-party, no submission format or grading given
- [Glassdoor interview listing for Postman, Glassdoor](https://www.glassdoor.com/Interview/Postman-Interview-Questions-E1926052.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): take-home, Zoom code review, onsite extension, AI reportedly allowed (senior software engineer, London, January 2026); machine-coding round (senior engineer, Bengaluru, August 2025); four stages of about an hour, no take-home (Bengaluru, November 2020; review dated 2020)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/postman-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

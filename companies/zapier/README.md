---
company: Zapier
slug: zapier
reported_format: "Official (post dated 21 June 2018): a short take-home skills test (a project spec in a GitHub repo, scoped to about four hours) then a live review; candidates report about 2.5 hours"
time_box: "about 4 hours scoped, 4 hours from starting the spec to submit a pull request (official); about 2 to 2.5 hours in 2026 candidate reviews"
last_reviewed: 2026-12-13
---

# Zapier take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/zapier](https://thita.ai/take-home-assignments/zapier?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small command-line tool that imports a CSV file of contacts, validates and de-duplicates it, and writes a clean file plus a rejects report. Use Python or JavaScript, in about four hours, and submit it as a branch with a PR description. The spec is deliberately short, so you will have to decide some things yourself and write your assumptions down.

### Requirements

1. Columns are `name,email,phone,signup_date`. A row is rejected, with a reason, if the email is malformed, the name is empty or the date is not `YYYY-MM-DD`.
2. Normalise emails (trim, lowercase) and phone numbers (digits only, keep a leading `+`).
3. Rows with the same normalised email are duplicates: keep the one with the latest `signup_date` (the later row in the file on a tie) and report the others as duplicates.
4. Write `clean.csv` in the original row order of the kept rows and `rejects.csv` with the original line number and reason. The exit code is non-zero if anything was rejected.
5. A PR description listing your assumptions (you cannot ask questions), what you tested and what you would do next.

### Stretch goals

- Stream the file so memory stays flat for a million rows.
- Add a `--dry-run` flag that prints the summary and writes nothing.
- Report near-duplicates that differ only by a `+tag` in the email.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Validation, normalisation and duplicate rules as specified |
| Observable facts | Tests exist for each requirement, so a grader can tick them off |
| Design | Parsing, rules and output separated; no files touched in unit tests |
| Communication | PR description with assumptions, since clarifying questions are not possible |

### Time box

Four hours from starting, matching Zapier's stated limit. Start a timer.

### How to submit to yourself

There is no starter for this company, because Zapier supplies its own repo. Create a repository, write tests in your language's standard framework and open a pull request against your own main branch. Self-check list:

- two rows with the same email in different cases keep only the later signup;
- a malformed email lands in rejects.csv with its original line number;
- a file with only a header produces empty outputs and exit code zero;
- your PR description states each assumption you made in place of a clarifying question.

## How to stand out

1. Read the spec twice and record assumptions in the PR description. Zapier says candidates cannot ask clarifying questions.
2. Follow the setup document exactly and start the timer when you open the spec; the four hours count from then.
3. Write tests that map one-to-one to requirements. The rubric is based on observable facts, so make facts easy to observe.
4. Submit through a pull request, as the post describes, and keep commits readable.
5. Prepare for the follow-up call: reasoning, assumptions and improvements are its stated topics.
6. Do not rely on 2.5 hours; the official scope is four, and candidates say it is tight. Aim for a clean partial solution over a rushed complete one.
7. Use your normal resources, as the post allows, and keep notes of what you used in case you are asked.

## What candidates report

Zapier has published how its engineering take-home works: a spec in a private GitHub repo, a setup document, a time limit measured from when you start, and a rubric based on observable facts. Candidates add that a live review follows. Confidence: medium: the official post is dated 21 June 2018 (more than eight years old), and 2026 candidate reviews report about 2 to 2.5 hours rather than the four-hour limit, so the current process may differ.

| | |
|---|---|
| Roles | Engineering roles; senior software engineer reports from 2026 |
| Stack | Python and JavaScript for the projects candidates describe; the post says the test uses Zapier's stack and languages |
| Time box | Scoped to about four hours; four hours from starting the spec to submitting a pull request (official); about 2.5 hours in 2026 reports |
| Deliverable | A pull request, plus a README or PR description you can add afterwards |
| How it is graded | A rubric based on observable facts from the code, then a follow-up call on your reasoning (official) |

**Official (dated 21 June 2018).** Zapier's engineering blog explains that candidates get a project spec in a GitHub repo and a separate setup document, that they cannot ask clarifying questions so they should record reasonable assumptions, that the project is scoped to about four hours and that candidates then have four hours from starting the spec to submit a pull request. Graders use a rubric of observable facts, and a follow-up call covers reasoning, assumptions and improvements. The whole flow is automated with Zaps.

**Anecdotal.** 2026 Glassdoor reports for senior engineers say about 2.5 hours, an API with a client interface submitted as a branch or a small full-stack project in Python or JavaScript, a live review with two engineers afterwards, and in one case that the timing was too tight. Some candidates describe slow communication.

### Sources

- [Automated skills test (Zapier engineering)](https://zapier.com/engineering/automated-skills-test/), read 2026-12-13: official explanation of the format, time and grading
- [Glassdoor interview reviews for Zapier](https://www.glassdoor.com/Interview/Zapier-Interview-E1196705.htm), seen via search snippets 2026-12-13, individual reviews undated: 2026 candidate reports of time and tasks
- [Zapier software engineer interview guide (Interview Query)](https://www.interviewquery.com/guides/zapier-software-engineer), seen via search snippet 2026-12-13 (page not re-read; publication date not confirmed unless in the title): third-party outline of the loop

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/zapier-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

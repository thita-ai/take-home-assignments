---
company: Vercel
slug: vercel
reported_format: "Take-home of about 3 to 5 hours claimed by third-party guides (April 2026) for frontend and product roles; no official page and no first-hand account found"
time_box: "3 to 5 hours (third-party guide)"
last_reviewed: 2026-12-13
---

# Vercel take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/vercel](https://thita.ai/take-home-assignments/vercel?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a monorepo build planner. A repository has several packages, each described by a small JSON file listing its name, its source folder and the packages it depends on. `plan <repo> [--base manifest.json]` hashes every package's files, compares the hashes with a stored manifest from the previous run, and prints which packages are affected: those whose files changed, plus every package that depends on them directly or indirectly. It prints the affected packages in a valid build order (dependencies first). `--save` writes the new manifest.

### Requirements

1. Hashing is content-based, so touching a file without changing it affects nothing.
2. Dependents are found transitively and each package appears once, in a deterministic topological order.
3. A dependency cycle or a dependency on an unknown package is reported with the packages involved, not a stack trace.
4. The manifest is written atomically and only after a successful plan, so an interrupted run never leaves a half-written manifest.
5. `NOTES.md`: how you would keep the manifest in remote storage shared by CI, and what you cache.

### Stretch goals

- Ignore rules for files that never affect a build.
- A `--explain` mode that prints, for each affected package, the changed package that caused it.
- A dry-run that prints the plan without touching the manifest.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Changed and transitive dependents are exact; order is valid |
| Developer experience | Clear output, helpful errors, one-command usage |
| Safety | Atomic manifest write; no state change on failure |
| Communication | README that a stranger could follow |

### Time box

Four hours, in the middle of the 3 to 5 hours the third-party guides give. That range is unconfirmed, so follow the limit in your own brief.

### How to submit to yourself

Plan a small repo with three packages in a chain, change a file in the first and confirm all three are affected in order; change only the last and confirm only it is affected; then break the manifest file and confirm you get a clear error.

## How to stand out

1. Treat the README as part of the product; a third-party guide says the write-up is weighed.
2. Care about developer experience: output, errors and defaults.
3. Keep the structure simple and conventional.
4. Handle errors explicitly; a failed run should leave no half-written state.
5. Be ready for a review conversation and a live extension.
6. Show modern frontend practice if the task is a UI: accessibility and performance basics.
7. Ask the recruiter to confirm the time box; the figures come from third-party guides.

## What candidates report

Third-party guides say Vercel gives a take-home of about three to five hours, mostly for frontend and product engineering roles, after a recruiter call and a technical phone screen. Vercel itself has not published this (we found no Vercel page describing a take-home), and the guides' sources may not be independent. Confidence is low.

| | |
|---|---|
| Roles | Mainly frontend and product engineering |
| Stack | Modern React and server components are mentioned in snippets |
| Time box | About 3 to 5 hours |
| Deliverable | A small project: a collaborative feature, a tiny deployment CLI, or extending a mini-app under a constraint; a README and clear structure |
| How it is graded | The guide says reviewers weigh the write-up and the developer experience of the code; snippets add error handling and folder structure |

The techinterview.org guide (published 22 April 2026, updated 11 July 2026) says the take-home is a "3 to 5 hour focused project" used for most frontend and product-engineering roles, and that quality of write-up and developer experience of the code weigh heavily. It places the take-home after a recruiter call and a technical phone screen and before a four-to-five round onsite. Snippets from TechPrep and similar guides mention a follow-up review conversation and possibly extending the feature live; one mentions a file-management app as a reported example. A Glassdoor snippet from July 2025 mentions a two-week process, and Glassdoor experiences are mixed.

### Sources

- [Vercel interview guide 2026 (techinterview.org)](https://www.techinterview.org/companies/vercel/), published 2026-04-22, updated 2026-07-11, read 2026-12-13: 3 to 5 hours, frontend and product roles, write-up and DX weighed; third-party and uncited
- [Vercel's interview process (TechPrep)](https://www.techprep.app/blog/vercel-interview-process), undated 2026 guide, read 2026-12-13 (search snippet only; our fetch was rate limited): repeats the 3 to 5 hour claim, possible live extension
- [Vercel frontend engineering interview guide 2026 (techinterview.org)](https://www.techinterview.org/post/3233474954/vercel-frontend-engineering-interview-2026/), undated, read 2026-12-13 (search snippet only): frontend loop
- [Glassdoor interview reviews for Vercel, seen via search, July 2025](https://www.glassdoor.com/Interview/Vercel-Interview-Questions-E6510369.htm), read 2026-12-13 (search snippet only; review date not confirmed beyond July 2025): a two-week process; we cannot tell which stage it describes

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/vercel-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

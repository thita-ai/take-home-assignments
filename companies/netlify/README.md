---
company: Netlify
slug: netlify
reported_format: "Practical or take-home work reported by some candidates; Netlify's own 2018 post describes practical contribution work instead of knowledge tests"
time_box: "unknown"
last_reviewed: 2026-12-13
---

# Netlify take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/netlify](https://thita.ai/take-home-assignments/netlify?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write a small static-site build and redirect tool. Input is a folder of Markdown files and a `_redirects` file with lines of `from to status`, as web hosts commonly support. Output is a mapping you can serve from. Implement a resolver `resolve(path)` that returns either a rendered page or a redirect decision. Any language, in about four hours.

### Requirements

1. Map `/docs/intro.md` to the URL `/docs/intro/` and `/index.md` to `/`.
2. Parse `_redirects` with comments and blank lines; support splat rules like `/old/* /new/:splat 301` and first-match-wins ordering.
3. Detect redirect loops at load time and report the rule chain.
4. `resolve(path)` returns `('page', content)`, `('redirect', target, status)` or `('404',)`; trailing slash differences redirect to the canonical form.
5. README with assumptions, rule precedence, and what you would add for real traffic.

### Stretch goals

- Support country or language conditions on rules.
- Add a rules compiler that produces a trie for faster matching and benchmark it.
- Add a `--check` mode that lints rules for shadowed entries.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Precedence, splats, loops and canonical URLs |
| Design | Parsing and matching separate; easy to add rule types |
| Tests | Shadowed rules, loops, trailing slashes, empty file |
| Communication | Plain explanation of precedence decisions |

### Time box

Four hours.

### How to submit to yourself

There is no starter for this company. Write your own tests. Self-check list:

- `/a/*` with `:splat` rewrites `/a/b/c` to the right target;
- rule order decides when two rules match;
- a rule chain A to B to A is reported at load time;
- `/docs/intro` and `/docs/intro/` resolve to one canonical form;
- an empty redirects file does not crash.

## How to stand out

1. Ask the recruiter what the practical step is for your role. Netlify's own post says it prefers realistic work, and a candidate reports a vague take-home.
2. If the brief is vague, write down your interpretation before you start, and send a clarifying question if you can.
3. Show practical judgment: small working tool, honest README, not a framework.
4. If open source contribution is part of the loop, read the project's contribution guide and pick a small, real issue.
5. Prepare to discuss trade-offs in the web platform: caching, redirects, build times.
6. Keep a short list of what you cut and why.
7. Be ready to speak to your experience with deployment and CDNs.

## What candidates report

Netlify has used practical hiring work, according to its own 2018 blog post, and a 2019 candidate describes a vague take-home after the engineering interviews. We found nothing current and official.

| | |
|---|---|
| Roles | Engineers (reports); a program manager review also mentions homework |
| Stack | Web platform, JavaScript and infrastructure; unspecified by reports |
| Time box | Unknown |
| Deliverable | A project, discussed with interviewers |
| How it is graded | Not published; the 2018 post argues for realistic work over knowledge tests |

**Official, dated.** A 2018 Netlify blog post describes an interview process with practical work in which candidates contributed to the Apache Traffic Server open source project, arguing that this is more realistic than a test of what you already know.

**Anecdotal.** A 2019 San Francisco candidate got a take-home project after the engineering interviews and called its brief very vague. A February 2022 review of a program manager process mentions multiple screens, interviews and homework. A January 2025 engineer review is negative about the process. None of this is current policy.

### Sources

- [An interview process to learn from: ImageMagick lessons and ATS contributions (Netlify blog, 2018)](https://www.netlify.com/blog/2018/11/01/an-interview-process-to-learn-from-imagemagick-lessons-and-ats-contributions/), read 2026-12-13, published 2018-11-01: a candidate's account of a work-sample interview (an ImageMagick plug-in built over about a weekend and presented), not a standard take-home: official, dated description of practical interview work
- [Glassdoor interview listing for Netlify, Glassdoor](https://www.glassdoor.com/Interview/Netlify-Interview-E1426251.htm), seen via search 2026-12-13 (listing and review pages not opened or blocked, so claims come from search snippets; review dates only where stated): candidate report of a vague take-home; engineer reports across years

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/netlify-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

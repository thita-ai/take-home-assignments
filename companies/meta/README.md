---
company: Meta
slug: meta
reported_format: "No standard take-home is documented. The core loop is live coding; a few candidate reports mention a recruiter-issued take-home and a take-home online code assessment, and an AI-assisted onsite coding round is reported since late 2025"
time_box: "Reported take-homes: three days (one Glassdoor review, late July 2026); about 60 minutes for a take-home skills test (one university-grad review, undated). Live coding rounds are about 45 minutes; the AI-assisted round about 60 minutes"
last_reviewed: 2026-12-13
---

# Meta take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/meta](https://thita.ai/take-home-assignments/meta?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/suggest.py` has `suggest(graph, user, k)` which recommends people a user may know, ranked by number of mutual friends. It works on tidy data. Real data has one-sided edges, blocked users and enormous hub accounts.

### Requirements

1. Keep the baseline tests passing.
2. Write `NOTES.md` on how the baseline's cost grows with the number of friends of friends, and where it would break at scale.
3. Add tests of your own for at least three edge cases.

### Stretch goals

- `STRETCH=1 make test`: a `blocked` set that is never suggested, and edges that only appear on one side being treated as mutual.
- Cap the work done for accounts with huge friend lists and say what you lose.
- Add a second signal, such as shared groups, and explain how you weighted it.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Deterministic output; self and existing friends never suggested |
| Design | Signal computation separate from ranking |
| Tests | Edge cases written down as tests |
| Communication | Complexity discussion with an honest scale limit |

### Time box

Three hours. (The only reported take-home time boxes are three days and about 60 minutes, so this is a middle choice, not a reported figure.)

### How to submit to yourself

```
cd companies/meta/starter
make test
STRETCH=1 make test
```

## How to stand out

1. Do not assume a take-home is coming. Prepare for live coding under time pressure first, since that is what most sources describe.
2. Practise verifying your own code without running it; one guide says you cannot run code in the phone screen.
3. For the AI-assisted round, practise reading generated code critically and writing tests that would catch its mistakes.
4. State complexity out loud, and name the input size that would break your approach.
5. Keep solutions plain: clear names, early returns, no cleverness you cannot explain.
6. If you do receive a take-home, follow the invitation's tool policy exactly and ask when it is silent.

## What candidates report

Meta does not appear to use a standard take-home for software engineers, but a few candidate reports describe one, so we do not say "none". Prep guides and Meta's own careers blog describe a loop built around live coding. Everything below about take-homes is anecdotal (anonymous reviews seen via search, which we could not open on the original pages).

| | |
|---|---|
| Roles | Software engineers at several levels (prep guides); one product software engineer, one university-grad role and one unspecified software engineer in the take-home reports |
| Stack | Your choice of language in live rounds; no take-home stack reported |
| Time box | Take-home reports: three days (one report), a take-home skills test of about 60 minutes with five questions (one report). Live coding rounds about 45 minutes; the newer AI-assisted round about 60 minutes (prep guides) |
| Deliverable | Take-home reports: implement a problem and submit it to a technical reviewer (one report). Live rounds: working solutions in a shared editor, explained aloud |
| How it is graded | Not published as a rubric; guides say problem solving, verification of your own answer and, in the AI-assisted round, how you check the assistant's output |

**Take-home reports (anecdotal, hedged).** A Glassdoor interview review for a Meta software engineer, from late July 2026 and seen via search, describes a take-home problem issued by a recruiter, with three days to implement it and submit it to a technical reviewer; the candidate reports no offer. Another review, for a product software engineer in Seattle (the search summary dated it October 2025, which we could not confirm), says the recruiter steps included a "take home online code assessment" and a separate take-home behavioural assessment before the technical screen. A university-grad review (undated) describes a take-home of about five questions in 60 minutes. A Blind post mentions a take-home due in five days, but for a non-technical role, so we do not count it. We could not open the Glassdoor pages themselves, so we do not cite individual review IDs. Because the evidence is a handful of anonymous reviews, treat a take-home as a team- or recruiter-dependent exception.

**The loop, per third-party guides.** Recruiter screen, a proctored online assessment for some candidates (Aced, formerly Exponent, describes a CodeSignal challenge of about 90 minutes and says not everyone sees it), a technical phone screen with two coding problems, then a virtual onsite with coding, design (for more senior levels) and behavioural rounds. The Aced guide says an AI-assisted coding round of about 60 minutes has replaced one of the two onsite coding rounds across SWE loops since late 2025. These guides disagree on details, so confirm with your recruiter.

If you have been sent a take-home for a Meta role, its rules come from your invitation, not from this page.

### Sources

- [Preparing for your software engineering interview at Meta, Meta Careers blog](https://www.metacareers.com/blog/preparing-for-your-software-engineering-interview-at-meta/), dated 6 October 2022 (first published 27 June 2016), read 2026-12-13: 45-minute phone screen with two coding problems; no take-home mentioned
- [Meta software engineer interview guide, Aced (formerly Exponent)](https://www.aced.io/guides/meta-software-engineer-interview), undated page marked 2026, read 2026-12-13: proctored CodeSignal online assessment of about 90 minutes for some candidates; AI-assisted onsite round of about 60 minutes since late 2025; no take-home mentioned
- [SWE interviews at Meta explained by a former interviewer, Hello Interview](https://www.hellointerview.com/blog/the-meta-swe-interview), undated, seen via search 2026-12-13: stages of the loop
- [Glassdoor interview reviews for Meta, software engineer roles](https://www.glassdoor.com/Interview/Meta-Software-Engineering-Interview-Questions-EI_IE40772.0,4_KO5,25.htm), review dates from late July 2026 and earlier, seen via search 2026-12-13, pages did not load: a three-day recruiter-issued take-home; a "take home online code assessment"; a 60-minute, five-question take-home for a university-grad role

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/meta-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

---
company: Google
slug: google
reported_format: "No standard take-home; scattered reports of an online assessment (a 2020 experienced-hire report of three project-based tasks in 90 minutes; intern reports of two problems)"
time_box: "about 90 minutes of work inside a 7-day window (one August 2020 report)"
last_reviewed: 2026-12-13
---

# Google take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/google](https://thita.ai/take-home-assignments/google?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/problems.py` holds two short algorithm problems of the kind intern reports describe: merging intervals and the longest substring without repeats. The baselines are correct but slow. This is a generic practice set, clearly not a Google exercise.

### Requirements

1. Keep all correctness tests green for both functions.
2. Rewrite `merge_intervals` to run in O(n log n).
3. Rewrite `longest_unique_window` to run in O(n).
4. Add three tests of your own per function covering inputs the existing tests do not.
5. `NOTES.md`: the complexity of each version, and how you checked that the fast version agrees with the slow one.

### Stretch goals

- Write a randomised test that compares the new versions against the baselines on thousands of small inputs.
- Extend intervals to accept open and closed ends and justify the merge rule.
- Handle a stream of intervals arriving online.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | All tests, including empty and touching intervals |
| Optimisation | Sort-and-sweep and sliding window, with the reasoning stated |
| Tests | Your added cases and a randomised cross-check |
| Communication | Complexity written down, trade-offs honest |

### Time box

Ninety minutes, matching the one reported assessment length (Blind, 2020).

### How to submit to yourself

```
cd companies/google/starter
make test                 # correctness passes, speed tests skipped
STRETCH=1 make test       # speed tests fail until you optimise
```


## How to stand out

1. Confirm with your recruiter what the format is. This is rare enough that you should not guess.
2. If it is an online assessment, practise the platform first and read all the problems before you start typing.
3. State complexity out loud in comments or notes; reviewers in algorithm loops read for it.
4. Test the boundaries first: empty input, one element, touching intervals, all-duplicate strings.
5. Keep a randomised cross-check against a slow, obviously correct version. It is the fastest way to trust a clever rewrite.
6. Do not over-engineer a short assessment. Clean and correct beats elaborate.
7. Plan for the phone interview that reports say follows: you may be asked to extend or explain a solution live.

## What candidates report

Google is not known for take-home assignments, and the only reports we found are scattered online assessments: one experienced-hire report from August 2020 and intern or early-career reports. We say so plainly.

| | |
|---|---|
| Roles | One experienced engineer (6+ years, Blind, August 2020); intern and early-career roles in the Glassdoor and Jointaro reports |
| Stack | Not stated in the reports we read |
| Time box | 90 minutes of work with a 7-day window to start it (one Blind post); no figure from Google |
| Deliverable | Online submission: three tasks "based on a real project" (2020 Blind post), or two coding problems (intern reports, snippets) |
| How it is graded | Unknown; a technical phone screen followed in the reports. The 2020 author could not finish all three tasks and wondered whether it affected level |

**What is reported.** A Blind post dated 30 August 2020, from an engineer with over six years of experience, describes a timed online assignment with a 90-minute limit and a 7-day window to submit. It had three tasks based on a real project, the author finished only one, and a technical phone screen followed about three days later. A commenter had not heard of Google using take-homes, and the author suspected it might inform level decisions. Separately, a Glassdoor internship report (undated here) describes an online assessment of two questions followed by two phone interviews, and a Jointaro report from 2016 and one from February 2025 are described in search snippets as two-problem assessments before a phone interview. We could not open the Jointaro pages.

**What we did not find.** No official Google page describing a take-home, and no recent report for experienced engineers (the one experienced-hire post is six years old). Please do not read this as a rule; read it as a gap.

### Sources

- [Google technical phone interview with online take-home, 90 minutes (Blind)](https://www.teamblind.com/post/google-technical-phone-interview-with-online-take-home-90-minutes-assignment-sxe3keq2), read 2026-12-13, posted 2020-08-30: 90-minute limit, 7-day window, three project-based tasks, experienced candidate
- [Google interview reviews, internship (Glassdoor listing)](https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm), seen via search 2026-12-13, listing page, reviews undated here and not individually opened: online assessment of two questions then two phone screens (intern)
- [Google interview experiences (Jointaro listing)](https://www.jointaro.com/interviews/companies/google/experiences/), seen via search 2026-12-13, page returned 429 so reports are from snippets only, dated 2016-12 and 2025-02: two-problem assessment before a phone interview

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/google-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

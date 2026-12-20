---
company: Composio
slug: composio
reported_format: "Timed take-home on an assessment platform with AI tools allowed, followed by a short recorded code walkthrough (one candidate report, August 2026)"
time_box: "150 minutes (one candidate report)"
last_reviewed: 2026-12-13
---

# Composio take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; free): [thita.ai/take-home-assignments/composio](https://thita.ai/take-home-assignments/composio?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/dedupe.py` receives a list of contact records (`id`, `name`, `email`). `find_duplicates` returns pairs of ids that probably
describe the same person. The baseline matches only identical email strings. Real contact lists have case differences, plus-tags
(`ana+news@x.io`), names written in different orders, and shared mailboxes such as `info@` used by several different people.

### Requirements

1. Keep the baseline tests passing.
2. Build a small evaluation set of at least twenty labelled pairs (same person or not) from records you write yourself, and report precision and recall of your matcher on it.
3. Write `NOTES.md`: how you decided what counts as a duplicate, what noise you saw, and what you filtered.
4. Commit in small steps with messages that say what changed.

### Stretch goals

- Make `STRETCH=1 make test` pass: ignore case and plus-tags, never link two different people through a shared mailbox, and accept names in "Last, First" order.
- Add a confidence score to each pair and let the caller set a threshold.
- Make it fast enough for 100,000 records (hint: do not compare every pair).

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Baseline tests pass; no hard-coded addresses or names |
| Design | Matching rules are separate, named and easy to turn off one by one |
| Tests | An evaluation set you wrote, with numbers before and after each rule |
| Communication | Notes that name false positives you found and how you removed them |

### Time box

Two and a half hours, to match the reported limit. Stop on time and write the notes with what you have.

### How to submit to yourself

```
cd companies/composio/starter
make test
STRETCH=1 make test
```

Then record a ninety-second explanation of your design without looking at the code. If you cannot, your design is too tangled.

## How to stand out

1. Build the evaluation set before the clever matching. The one report's author says this mattered most.
2. Look at your false positives by hand and write down three, with the rule that removed each.
3. Commit small and often. A reviewer reading the history should see the order you thought in.
4. If AI tools are allowed, keep the conversation tidy: ask narrow questions, and be able to explain every line you kept.
5. Practise the recorded walkthrough. Explain the data flow in order: input, matching, filtering, output, what you would test next.
6. Make it work for data you have never seen. Run your matcher on a second made-up list before you submit.
7. Watch the clock and the token budget; stop adding features at the halfway point and start cleaning.

## What candidates report

We found one public candidate report, for a new-grad full-stack role, and it describes a timed take-home with AI tools allowed and a recorded walkthrough afterwards. One report is not a standard. Treat the specifics as one data point and the invitation email as the source of truth.

| | |
|---|---|
| Roles | New-grad full-stack engineer (one report) |
| Stack | Not fixed in the report |
| Time box | 150 minutes (one report) |
| Deliverable | Code and a short recorded explanation afterwards (one report) |
| How it is graded | The prompt reportedly names quality and structure, and small incremental commits; the report's author weights building your own evaluation set heavily |

The single report is a PracHub post dated 25 August 2026. It says AI use is encouraged and tracked, that solutions must generalise rather than hard-code, and that a short recorded walkthrough follows submission. We deliberately do
not retell the task itself or the platform mechanics, because the invitation will state them and our practice task is a different problem.

What we could not find: any second report, the role mix beyond new-grad full-stack, or anything official from the company. A
second page we looked at (an aggregated interview guide from Dataford) could not be read (it returned an error when we fetched it), so we
do not use it.

### Sources

- [Composio New Grad Fullstack Engineer interview experience, PracHub](https://prachub.com/interview-experiences/composio-new-grad-fullstack-engineer-interview-experience-ai-assisted-take-home-plus-a-one-take-code-walkthrough-video), published 25 August 2026, read 2026-12-13: the time box, AI rules, grading criteria (single candidate report, outcome pending when posted)

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/composio-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

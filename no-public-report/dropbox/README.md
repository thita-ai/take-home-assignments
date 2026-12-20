---
company: Dropbox
slug: dropbox
reported_format: "No take-home found; guides describe a CodeSignal coding assessment, then a final of four to five one-hour live rounds (Aced, Dec 2026)"
time_box: "About one hour for the CodeSignal assessment (interviewing.io, undated); final of four to five one-hour interviews (Aced, Dec 2026)"
last_reviewed: 2026-12-13
---

# Dropbox take-home assignment

## Practice assignment

*No public take-home has been reported for Dropbox; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/dropbox](https://thita.ai/take-home-assignments/dropbox?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Write the core of a file sync client's change detector. Given two snapshots of a directory tree, each file described by path, size and a list of chunk hashes, produce the list of operations that turns the old snapshot into the new one: upload only chunks that changed, delete removed files, and detect renames so that moved files are not re-uploaded.

### Requirements

1. Output a deterministic operation list: `create`, `update` (with changed chunk indexes), `delete`, `rename`.
2. A file whose chunks are identical at a new path is a rename, not a delete plus create.
3. An unchanged tree produces no operations.
4. Tests for edge cases you list in your notes.

### Stretch goals

- Handle files that were both renamed and edited.
- Decide how to resolve conflicting edits from two devices and write the policy down.
- Estimate bytes uploaded for an operation list.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | No operations for equal trees; renames detected |
| Design | Hashing and diffing separated from operation planning |
| Tests | Tests on empty files, duplicate content and swapped names |
| Communication | Notes explain how duplicates are tie-broken |

### Time box

Three hours.

### How to submit to yourself

No starter. Write your own `unittest` tests, standard library only. Then explain in your notes how this scales to a hundred thousand files.

## How to stand out

1. Expect live coding. Practise the editor: multiple files, running tests and debugging under a clock.
2. Practise practical problems, not only puzzles; Aced says the challenges assess code structure and flexibility.
3. For senior roles, prepare system design: sync, chunking, deduplication and conflict handling are natural topics.
4. State the data size that would break your approach.
5. Keep code tidy enough to read in a code-review round.
6. If you are sent a take-home anyway, read its rules carefully, because it is not in the public reports.

## What candidates report

We found no report of a Dropbox take-home for software engineers. Guides describe a CodeSignal-style assessment and live rounds. One Glassdoor snippet mentions a multi-part online implementation exercise for a staff role, which is the nearest thing to a take-home we saw. This page says that plainly.

| | |
|---|---|
| Roles | Software engineers at several levels, including product and staff |
| Stack | Your choice in live rounds; a web-based editor with multiple files in one report |
| Time box | About one hour for the online assessment (interviewing.io, undated); four to five one-hour interviews in the final (Aced, Dec 2026) |
| Deliverable | Working code in an editor |
| How it is graded | Guides say practical coding context plus computer-science fundamentals; system design carries more weight at senior levels |

Aced's page (updated December 2026) describes a 30-minute recruiter call, a CodeSignal challenge of one or two problems for technical roles and a final of four to five one-hour interviews over one or two days, about a month overall. interviewing.io (undated, secondary) says one hour for the assessment, and that CodeSignal's AI assistant is required during it. A staff-level review (undated snippet) mentions a four-part implementation exercise in a web IDE, two coding interviews, a design round, a project deep dive and a behavioural round. One candidate advises getting very comfortable with the editor, because you may need to handle several files and debug.

### Sources

- [Dropbox interview questions, interviewing.io](https://interviewing.io/dropbox-interview-questions), undated, read 2026-12-13: one-hour CodeSignal assessment, onsite sets, AI rules (secondary source, based on conversations with engineers)
- [Dropbox interview process, Aced (formerly Exponent)](https://www.tryexponent.com/blog/dropbox-interview-process), updated December 2026, read 2026-12-13: stages, CodeSignal challenge, final round shape
- [Glassdoor interview listing, Dropbox](https://www.glassdoor.com/Interview/Dropbox-Interview-Questions-E415350.htm), undated reviews 2016-2026, seen via search December 2026, read 2026-12-13 (snippet only, page returned 403): coding challenges, code review rounds, staff four-part web-IDE exercise

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/dropbox-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

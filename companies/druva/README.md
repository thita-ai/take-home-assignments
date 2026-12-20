---
company: Druva
slug: druva
reported_format: "Mostly an online coding round, technical interviews and a techno-managerial or HR round; older reports (one dated 2016 in search results) mention a practical assignment (an objective test and one data-structure program) done at home or on the day; a Jointaro report for a performance-testing role (February 2021) describes a take-home of about 3-5 tasks over about four days"
time_box: "Not stated for the practical assignment; about four days for the 2021 performance-testing take-home; timed online tests of 70-75 minutes and live rounds otherwise"
last_reviewed: 2026-12-13
---

# Druva take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/druva](https://thita.ai/take-home-assignments/druva?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build an in-memory store that backs up named files, each a byte string, by splitting them into fixed-size chunks and storing each distinct chunk once.

### Requirements

1. `backup(name, data)` stores a version of a file; versions are numbered per name from 1.
2. Identical chunks across files and versions are stored once, identified by a content hash from the standard library.
3. `restore(name, version)` returns the exact bytes; an unknown name or version is an error.
4. `stats()` returns logical bytes written, physical bytes stored and chunk count.
5. `delete(name, version)` removes a version and frees chunks no longer referenced by any version.
6. Tests: empty file, file shorter than one chunk, two files sharing chunks, deleting a version that shares chunks with another.

### Stretch goals

- Content-defined chunking so an insertion at the start does not change every later chunk.
- Verify integrity on restore and detect a corrupted chunk.
- A reference-count audit function.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Round trip exact; reference counts correct after deletes |
| Data structures | Maps for hash to chunk and counts |
| Tests | Sharing and deletion covered |
| Reasoning | Notes on hash collisions and memory |

### Time box

Two hours for the core, three with stretch goals.

### How to submit to yourself

Round-trip random data of many sizes through your store and compare.

## How to stand out

1. Strong data-structure fundamentals matter most in the reports: practise strings, linked lists and partitioning problems such as the Dutch national flag.
2. For campus roles, expect a coding round before interviews and prepare for it under time.
3. For staff roles, refresh OS and networking: multithreading, TCP versus UDP.
4. Know your resume. Reports mention questions based on it.
5. For senior roles, prepare a design discussion on data archiving or backup: chunking, deduplication, retention, restore speed.
6. If you are offered a practical assignment, ask whether it is at home or in person, as the old (2016-era) reports say either was possible.
7. Treat older accounts as dated; ask the recruiter for the current stages.

## What candidates report

Druva is the data-protection and backup company (cloud backup for endpoints, servers and SaaS data), with large engineering teams in Pune. We found old reports of a practical assignment (one dated 2016) and one 2021 take-home for a performance-testing role, and none recent for software engineers. Reports from 2023 to 2026 describe tests and interviews.

| | |
|---|---|
| Roles | Software engineer (Pune, campus), staff and senior staff engineers (India), a principal-level design prompt |
| Stack | Not stated |
| Time box | Not stated for the assignment |
| Deliverable | A coding test; in one old report, an objective test plus a data-structure program |
| How it is graded | Problem solving and data structures; resume-based questions, OS and networking topics at staff level |

**What recurs.** Three rounds in several reports: a coding round, a technical interview and a techno-HR or managerial round. Data structures on strings and linked lists, and the Dutch national flag problem, appear in more than one account.

**What is a single report.** The practical assignment that could be done at home or at the in-person interview; a data-archiving service design prompt for principal level; OS and networking questions (multithreading, TCP versus UDP) for staff level; a May 2026 senior staff report in which the candidate reached salary discussions.

**What we could not find.** The content of the practical assignment, and any take-home for software engineers after 2021. The Glassdoor and LeetCode pages returned 403 to our fetch, so those are search snippets; the two GeeksforGeeks write-ups loaded and carry only "last updated" dates.

### Sources

- [LeetCode Discuss: Druva, Senior Staff Software Engineer, May 2026, India](https://leetcode.com/discuss/post/8608966/druva-sr-staff-software-enginner-may-202-njo4/), May 2026 per its title, read 2026-12-13 (403; search snippet only): recent senior staff loop
- [LeetCode Discuss: Druva Software Engineer, Pune, Sept 2021, on campus](https://leetcode.com/discuss/interview-experience/1709103), September 2021 per its title, read 2026-12-13 (403; search snippet only): campus process
- [GeeksforGeeks: Druva interview experience for software engineer](https://www.geeksforgeeks.org/?p=1045952), last updated 23 July 2025 (original date not shown), read 2026-12-13 (loaded): coding round of 3 easy-to-medium problems plus 10 MCQs in 70 minutes, a technical interview, a techno-HR round; no practical assignment
- [GeeksforGeeks: Druva interview, staff software engineer, development](https://www.geeksforgeeks.org/?p=468148), last updated 15 July 2025 (original date not shown), read 2026-12-13 (loaded): 75-minute Mettl online assessment, then three technical rounds and a cultural fit round; no take-home
- Glassdoor interview reviews for Druva, Pune, seen via search, December 2026 (review pages not loaded; a 2016 Pune review and an older one are quoted in search results as "Practical Assignment (which can be done at home or on the day of F2F interview)"): [Druva interview listing](https://www.glassdoor.com/Interview/Druva-Interview-Questions-E498047.htm), read 2026-12-13
- [Jointaro: Druva performance testing engineer, India, February 2021](https://www.jointaro.com/interviews/companies/druva/experiences/performance-testing-engineer-india-february-1-2021-no-offer-negative-f092dca1/), dated February 2021, read 2026-12-13 (search snippet only): take-home of about 3-5 tasks over about four days with a solution debrief, no offer; a testing role, so it may not transfer

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/druva-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

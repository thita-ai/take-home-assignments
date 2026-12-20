---
company: VMware
slug: vmware
reported_format: "No confirmed take-home. Reports describe a timed HackerRank test, a pairing exercise and live rounds; one commercial guide says a take-home may open the process"
time_box: "105 minutes for the online test in one 2022 report; unknown for any take-home"
last_reviewed: 2026-12-13
---

# VMware take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/vmware](https://thita.ai/take-home-assignments/vmware?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A backup service keeps point-in-time snapshots of virtual machines. Each snapshot has a VM id and a timestamp (integer seconds). A retention policy says: keep the newest `hourly` snapshots in distinct hours, the newest `daily` in distinct days, the newest `weekly` in distinct weeks (weeks start on Monday, UTC), and always keep the single most recent snapshot of each VM. A snapshot kept for any reason counts once. Write `retain(snapshots, policy)` returning the set of snapshot ids to keep, and `expired(snapshots, policy)` returning the ids safe to delete, sorted.

Within one bucket (an hour, a day or a week) the newest snapshot is the one kept. Buckets are counted per VM, newest first.

Example (invented): VM `a` has snapshots at 09:05, 09:50 and 10:20 on one day, and policy hourly=2. The 09:50 and 10:20 snapshots are kept (the newest in each of the two newest hours); the 09:05 one is expired unless another rule keeps it.

### Requirements

1. Python 3, standard library only. Integer timestamps; no `datetime` local-time surprises (UTC only).
2. Tests: empty input, one VM, two VMs with interleaved times, two snapshots in one bucket, a snapshot kept by two rules, a week boundary on Sunday/Monday, a policy with zeros.
3. State the complexity in the number of snapshots.
4. A short note on what happens with snapshots sharing the same timestamp, and why.

### Stretch goals

- Add a `monthly` rule (calendar months, UTC).
- Never expire a snapshot that is the parent of a kept snapshot (a parent id field), and show the cascade.
- Make `retain` incremental: add one snapshot and update the result without rescanning everything.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Buckets are per VM; overlapping rules count once; the newest-in-bucket rule holds |
| Reasoning | The note explains the tie-break and why it is deterministic |
| Testing | Boundaries: hour, day and Monday week starts, empty and zero policies |
| Efficiency | One sort per VM, then a single pass, with a justified cost |
| Communication | Complexity and assumptions stated |

### Time box

Two hours, a reasonable window for one problem plus tests and a note. If you want the timed shape instead, do three problems in 105 minutes.

### How to submit to yourself

Write the Sunday-to-Monday boundary as a test first. Then try five random inputs and check that the newest snapshot of every VM is always kept and nothing outside the policy survives.

## How to stand out

1. Ask which format your recruiter means: timed test, take-home or pairing. Reports and guides mention all three.
2. For a pairing exercise, narrate your thinking and ask questions; the exercise is a conversation.
3. Write comments that explain trade-offs, as the commercial guide advises; a trade-off comment shows judgement.
4. Know the basics of operating systems and networking; the reported test topics included networks and tokens.
5. Practise matrix and graph traversals, since one report included a minimum-energy matrix problem.
6. Check your equipment: one account says the webcam stayed on throughout.
7. Do not trust the guide's examples as leaked questions; prepare patterns, not answers.

## What candidates report

We found no candidate report of a true take-home at VMware. The evidence is: one 2022 account of a timed online test, a July 2025 campus test write-up, one Glassdoor report (unconfirmed date) of a pairing exercise, and an undated commercial guide that says a
take-home challenge may open the process, without a candidate source. We treat the take-home as unconfirmed. The practice task below is original, generic, and labelled as such.

| | |
|---|---|
| Roles | Software engineer; the 2022 test account was for a backend role under a full-stack hiring test |
| Stack | Any language on the test platform; the candidate in the 2022 account used Python |
| Time box | 105 minutes for three coding questions on HackerRank (2022 report) |
| Deliverable | Solutions on a timed platform; a pairing engineering exercise in one Glassdoor account |
| How it is graded | Unknown. The 2022 account says the webcam had to stay on and that difficulty was moderate to high |

**What recurs.** Recruiter and hiring-manager conversations, an online coding test, then technical rounds. The online test topics in the one detailed account were a network-formation problem,
authentication token expiry, and a matrix traversal for minimum energy.

**What is a single report.** The pairing exercise, the 105-minute HackerRank test (2022) and the webcam condition are each one account. The 2025 campus test (four sections, one 30-minute coding question) is a different route. The guide's examples of a hypervisor-scheduling component or a distributed cache
are from a third-party site and are not confirmed by a candidate.

### Sources

- [VMware Software Engineer coding test and questions, CSE Stack](https://www.csestack.org/vmware-software-engineer-coding-test-questions/), page last updated March 2022, read 2026-12-13 (page loaded): HackerRank, three questions, 105 minutes, webcam on. Over four years old, and from before Broadcom completed its acquisition of VMware (November 2023)
- [VMware Interview Guide (2026): What to Expect, codinginterview.com](https://www.codinginterview.com/guide/vmware-interview/), undated (title says 2026), read 2026-12-13 (page loaded): "The process may begin with a take-home challenge or short, timed task via platforms like HackerRank or Codility", with example tasks such as a hypervisor-scheduling or distributed-cache component. Commercial guide, not a candidate report
- [VMware Interview Experience (On-Campus), GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/vmware-interview-experience-on-campus-3/), page last updated 23 July 2025, read 2026-12-13 (page loaded): campus online test in four sections (10 aptitude questions in 15 minutes, 19 technical questions, 1 coding question in 30 minutes, predict-the-output MCQs); campus route only
- Glassdoor interview reviews for VMware, software engineer, seen via search 2026-12-13 ([listing](https://www.glassdoor.com/Interview/VMware-Software-Engineer-Interview-Questions-EI_IE12830.0,6_KO7,24.htm), page did not load for us, review dates unconfirmed): a pairing engineering exercise alongside recruiter and hiring-manager rounds
- [VMware Interview Preparation, GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/vmware-interview-preparation/), page last updated 21 August 2025, read 2026-12-13 (page loaded): resource list only; says nothing about a take-home or coding test

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/vmware-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

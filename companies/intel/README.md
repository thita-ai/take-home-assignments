---
company: Intel
slug: intel
reported_format: "Role-dependent: single reports of project take-homes (a card game, a Web API CRUD app, a multi-day GPU project); timed assessments for new grads"
time_box: "6 to 8 hours (one report) to a week (one GPU report); assessments 60 to 90 minutes"
last_reviewed: 2026-12-13
---

# Intel take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/intel](https://thita.ai/take-home-assignments/intel?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Implement a fixed-size ring buffer with an API like a hardware queue: `push`, `pop`, `peek`, `__len__`, with a capacity set at construction. A full buffer rejects pushes with a defined behaviour (configurable: raise, drop newest or overwrite oldest). Then build a small simulation where a producer and a consumer run at different rates and report dropped items.

### Requirements

1. Constant-time operations with no list shifting.
2. The three overflow policies behave exactly as documented, each with tests.
3. A simulation script with a fixed random seed that prints throughput and drops.
4. `NOTES.md`: the memory layout you used and how it would change in C.

### Stretch goals

- Bulk `push_many` and `pop_many` without per-item overhead.
- A bit-twiddling version that requires power-of-two capacity and uses masking.
- Describe the memory-ordering issues if producer and consumer were separate threads.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Wrap-around at both ends; empty and full distinguished |
| Systems sense | Clear explanation of indices, masks and layout |
| Tests | Boundary tests at capacity, empty, and after wrap |
| Communication | Notes link design choices to hardware realities |

### Time box

Four hours, our own figure for a task this size (the reported card-game take-home was 6 to 8 hours for a whole app).

### How to submit to yourself

Run your own tests, then read your notes and check you can explain full versus empty without a spare counter or a spare slot.

## How to stand out

1. Distinguish empty from full explicitly and explain your trick.
2. Show the C version of the data layout even if you coded in Python.
3. Test wrap-around by pushing more items than the capacity several times over.
4. Mention concurrency hazards without overclaiming a solution.
5. For a large project brief, cut scope in writing and deliver a working core.
6. Ask about expected effort: some reports say assignments ran days.
7. Prepare pointers, memory and bit manipulation for live rounds.

## What candidates report

Intel's engineers range from firmware to GPU software, and the take-home reports range just as widely. Each below is a single account, mostly Glassdoor and Jointaro snippets that are undated or only partly dated, so we cannot say any of them is typical. The one readable guide (dated 18 September 2026) mentions no take-home. Confidence is low.

| | |
|---|---|
| Roles | Software development engineer; GPU software development engineer; new-grad and intern roles for the timed assessment |
| Stack | A Web API CRUD app with TypeScript and SQL discussion (Penang report); Unreal Engine for GPU roles; C and C++ emphasised in a third-party guide |
| Time box | 6 to 8 hours for a card-game take-home (France report); 3 to 4 days and, in another review, one week for GPU projects; assessments of 60 to 90 minutes |
| Deliverable | A working program, app or environment; discussion afterwards |
| How it is graded | Unknown |

One reviewer called a three-to-four-day Unreal Engine assignment from a manager far too large; a more recent GPU review describes a week to build an environment for training AI in Unreal Engine. A November 2025 Penang report that ended in an offer describes a Web API CRUD take-home followed by a discussion of TypeScript, SQL and architecture. A third-party guide describes a timed assessment of two problems for new graduates and interns, and a loop of a screen, a technical screen, a panel and a manager round.

### Sources

- [Intel Interview Guide (DesignGurus)](https://www.designgurus.io/blog/intel-interview-guide), read 2026-12-13, page dated 2026-09-18: stages, a timed online assessment of two problems (60 to 90 minutes) mainly for interns and new graduates, C and C++ emphasis; no take-home mentioned
- [Intel GPU software development engineer interview reviews (Glassdoor listing)](https://www.glassdoor.com.hk/Interview/Intel-Corporation-GPU-Software-Development-Engineer-Interview-Questions-EI_IE1519.0,17_KO18,51.htm), read 2026-12-13 (search snippets only, reviews undated in our snippets): Unreal Engine take-home reports of 3 to 4 days and about a week

Also seen via search and not opened, so no links: a Glassdoor France review of Intel (undated in our snippet; card-game take-home of 6 to 8 hours); a Jointaro report for a software development engineer in Bayan Lepas, Penang, dated 25 November 2025 (Web API CRUD take-home, ended in an offer).

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/intel-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

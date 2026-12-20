---
company: Scale AI
slug: scale-ai
reported_format: "Take-home early in the process, reported mostly for machine learning roles (NLP or computer vision choice, about a week); software engineer reports are sparse"
time_box: "about one week to return an ML task; about 2 hours for another role"
last_reviewed: 2026-12-13
---

# Scale AI take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/scale-ai](https://thita.ai/take-home-assignments/scale-ai?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/consensus.py` aggregates labels from several human workers into one answer per task, and reports each worker's agreement with the result. The baseline uses simple majority. Make it smarter by trusting reliable workers more.

### Requirements

1. Keep baseline tests green: majority vote, alphabetical tie-break, a repeated vote from the same worker keeps the last.
2. Implement `aggregate_weighted(labels)`: start with majority, compute each worker's accuracy against it, then re-vote with weights equal to accuracy. Iterate until the consensus stops changing or ten rounds pass.
3. On data where all workers are equally reliable it must return the same answer as majority.
4. Document convergence: can it oscillate? Show an input where it does, or argue why not.
5. `NOTES.md`: failure modes, such as a worker who is wrong on purpose and tasks with a single vote.

### Stretch goals

- Add a per-task confidence score and a threshold that routes low-confidence tasks to review.
- Estimate a confusion matrix per worker instead of one accuracy number.
- Compare against majority on a synthetic dataset you generate, and report where it helps and where it hurts.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Matches majority when it should; deterministic output |
| Design | Clear separation of vote, weight and iteration steps |
| Tests | Adversarial workers, ties, single votes, empty input |
| Communication | Honest about when weighting makes things worse |

### Time box

Four hours. The reported ML task runs for a week; this one does not need to.

### How to submit to yourself

```
cd companies/scale-ai/starter
make test                 # baseline passes, weighted tests skipped
STRETCH=1 make test       # weighted tests fail until you implement aggregate_weighted
```


## How to stand out

1. Find out your actual task type before you prepare. The public reports are mostly for ML roles, and a software engineering loop may differ.
2. If a model or library is allowed, say what is yours. One report says open-source use needed original parts.
3. Respect stated constraints such as model size. A report mentions a penalty, so read limits twice.
4. Prepare a short walkthrough of your approach; one unconfirmed report says you present later in the loop.
5. Show an evaluation, not only a result: a baseline, one improvement, and the number for each.
6. Write up failure cases you saw. Labelling and ML work is judged by how you handle noisy data.
7. Ask the recruiter whether live coding follows, since one report pairs the take-home with a live session.

## What candidates report

Scale AI's take-home is better documented for machine learning roles than for general software engineering. Reports describe a choice between an NLP and a computer vision task with a one-week window, possibly followed by a presentation. For software engineers we found one report of a coding challenge plus a live session.

| | |
|---|---|
| Roles | Machine learning engineer reports dominate; one software engineer report; AI engineer loop reported separately |
| Stack | Python and open-source ML libraries for the ML task; unknown for software engineering |
| Time box | About one week to return the ML task; roughly 2 hours for one other role |
| Deliverable | A model or solution plus, in one unconfirmed report, a later presentation |
| How it is graded | Unknown; one ML candidate says open-source libraries were allowed if you added original parts, with a size cap on models |

**What recurs.** The Exponent (now Aced) page, marked updated December 2026, says machine learning roles typically start with a take-home challenge in computer vision or NLP, followed by Python coding. A Glassdoor review (snippet only, undated here) describes the same two choices and about a week. A search snippet of the same Exponent guide said the work is later presented in the final round; that wording is not on the page text we could read, so treat the presentation as one unconfirmed report. Final loops are described as coding, ML fundamentals, system design and a culture conversation.

**What is one report.** An ML candidate says open-source libraries were allowed with your own contribution, and that models above a stated size were penalised. A software engineer report mentions a take-home based on NLP or computer vision followed by live coding. One role's task is said to take around two hours. The Exponent software engineer guide on the same page covers new grads and describes timed assessments, not a take-home. Some candidates say they cannot share questions.

### Sources

- [Scale AI interview process (Exponent, now Aced)](https://www.tryexponent.com/blog/scale-ai-interview-process), read 2026-12-13, page marked "Updated Dec 2026": ML roles typically start with a take-home in computer vision or NLP, then Python coding; its new-grad software engineer guide is separate
- [Scale interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Scale-Interview-Questions-E1656849.htm), seen via search 2026-12-13, Glassdoor returned 403 so snippets only and individual reviews could not be matched to claims, undated here: two take-home choices (NLP or computer vision) in about a week; a virtual onsite of coding, ML fundamentals, system design and culture; open-source libraries allowed with original parts

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/scale-ai-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

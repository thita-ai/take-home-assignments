---
company: Cohere
slug: cohere
reported_format: "Role-dependent practical assessment listed on the careers page; one report of a take-home building a streaming server"
time_box: "unknown; one source mentions a 48-hour window for a different role"
last_reviewed: 2026-12-13
---

# Cohere take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/cohere](https://thita.ai/take-home-assignments/cohere?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

`starter/retrieval.py` indexes a handful of documents and returns the best matches for a query with TF-IDF scoring, plus a `chunk` function that splits long text into overlapping pieces. It works on tiny, tidy corpora. Retrieval for a language model needs more.

### Requirements

1. Keep `search` returning `(doc_index, score)` best first, with a stable tie order.
2. Explain in `NOTES.md` why raw TF-IDF favours long, repetitive documents.
3. Add tests for chunk boundaries: empty text, text shorter than the window, overlap equal to size minus one.

### Stretch goals

- Normalise for length so repetition cannot win (BM25 is one standard answer; derive your own parameters and justify them).
- Implement `pack(chunks, budget)` that fills a token budget, in rank order, without splitting a chunk.
- Build a 10-query evaluation set and report recall at 1 and 3.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Scores are deterministic and explained |
| Judgment | A failure case found with data, not asserted |
| Tests | Boundary conditions covered |
| Communication | Notes show an evaluation, not only an implementation |

### Time box

Four hours. Spend the last hour on the evaluation set; it is what a reviewer will ask about.

### How to submit to yourself

```
cd companies/cohere/starter
make test
STRETCH=1 make test     # fails until scoring is length-normalised and pack() exists; the evaluation set is yours to write
```

## How to stand out

1. Build a tiny evaluation set first, so every change is measured.
2. Show a concrete failure of the baseline, such as a repeated word beating a relevant short document.
3. Treat edge cases as the main event: empty query, empty document, unicode, one-word queries.
4. If you build a streaming server, handle a client that disconnects mid-stream.
5. Use only what the invitation allows; ask about libraries and AI tools in advance.
6. Write a short "what I would do next" that names data you would need.
7. Be ready for a crawler-style graph question and a GPU job scheduling design in later rounds.

## What candidates report

Cohere lists a "role-dependent practical assessment" as a stage in its hiring process and says it may be a short technical screen, case study or take-home exercise. Public detail is thin: one engineering report describes a take-home and one search snippet mentions a 48-hour window for what is probably a different role. Confidence is low.

| | |
|---|---|
| Roles | Senior software engineer (one report); the careers page says the assessment depends on the role |
| Stack | Not stated |
| Time box | Not stated in the engineering report; a Glassdoor snippet mentions 48 hours for a probably different role |
| Deliverable | A server that streams words one at a time, like a language-model API (one report) |
| How it is graded | Reported emphasis on edge cases; otherwise unknown |

Cohere's careers page (read in full, undated, 2026 footer) lists six steps: application review, a 30-minute recruiter intro, a hiring manager chat, a role-dependent practical assessment ("you may complete a short technical screen, case study, or take-home exercise"), a final loop with future teammates and an offer, with all interviews by video conference. The one engineering report adds a technical interview built around a web crawler and a final round with system design (scheduling jobs on a GPU fleet) and a hiring manager discussion, over about five weeks. That report is dated only relatively (the interview about six months before the page was captured, in 2026). A different company, Cohere Health, shows up in many search results; we excluded it.

### Sources

- [Cohere careers](https://cohere.com/careers), read 2026-12-13, page undated: official stage list including a role-dependent practical assessment that may be a screen, case study or take-home
- [Cohere senior software engineer interview (aced.io)](https://www.aced.io/experiences/cohere-senior-software-engineer-interview-865daa), read 2026-12-13, relative dates only (about six months before capture): "Design and build a streaming server that streams words like an actual LLM server"; no time box given; one candidate
- [Cohere interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Cohere-Interview-Questions-E1779417.htm), seen via search snippets, undated, read 2026-12-13: a 48-hour deadline, probably another role; we could not confirm the exact review
- [Cohere interview guide 2026 (techinterview.org)](https://www.techinterview.org/companies/cohere/), seen via search snippet, 2026 per its title, read 2026-12-13: prep-site claims, low reliability

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/cohere-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

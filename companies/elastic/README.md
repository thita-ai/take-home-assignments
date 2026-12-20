---
company: Elastic
slug: elastic
reported_format: "Take-home reported for some teams (a Java task with three challenges); official process lists a 60 to 90 minute technical assessment for some roles"
time_box: "official assessment 60 to 90 minutes; take-home time box unknown"
last_reviewed: 2026-12-13
---

# Elastic take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/elastic](https://thita.ai/take-home-assignments/elastic?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Implement an inverted index in Java-style design, though you may write it in Python: add documents, remove documents and run boolean queries (`AND`, `OR`, `NOT`) over terms, returning matching document ids in sorted order. Then review a provided pull request description of a change to the tokenizer and write review comments as you would on a real PR.

### Requirements

1. Postings lists are kept sorted; `AND` uses a linear merge, not set conversion of everything.
2. Removal leaves no trace of the document in any postings list.
3. Document why you chose each data structure in `NOTES.md`.
4. A written review of a proposed tokenizer change (lowercasing and splitting on punctuation) listing three risks.

### Stretch goals

- Phrase queries using term positions.
- Skip pointers for faster `AND` on long lists, with a measurement.
- Compare memory use of lists against compressed deltas for a large synthetic corpus.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Data structures | Choices are justified against alternatives |
| Correctness | Boolean logic and removal are exact |
| Review skill | Comments are specific and prioritised |
| Communication | Trade-offs explained with measurements |

### Time box

Ninety minutes for the version that mirrors the official 60-to-90-minute assessment, or up to four hours for the full version with the review. No source gives a take-home time box.

### How to submit to yourself

Write unit tests, then reread your review comments and check each one names a concrete failure.

## How to stand out

1. Justify every data structure choice in writing.
2. Practise reviewing a pull request; reports mention a live review round.
3. Be ready to explain how you used AI, if you did; Elastic says it will ask.
4. Clarify vague scope in writing before building, since one reviewer warned about it.
5. Know the basics of how search engines index text: tokenizing, postings, scoring.
6. Check the language for your team's practical round.
7. Remember the official process includes peer, manager and leadership interviews; prepare for each audience.

## What candidates report

Elastic's official hiring page does not mention a take-home but does list a technical assessment for some roles. Candidate review snippets (Glassdoor, seen via search) describe a Java take-home with three coding challenges and, separately, a vaguely scoped one; no review could be opened and confirmed. Confidence is low: format varies by team and our candidate evidence is snippet-level.

| | |
|---|---|
| Roles | Engineering roles, including a distributed systems engineer (Austin, May 2025, search snippet) |
| Stack | Java in the take-home report; reports say roles are Java and JavaScript heavy; a practical round in JavaScript, Java or a live pull request review |
| Time box | Official: a technical assessment of 60 to 90 minutes for some roles; take-home time unknown |
| Deliverable | Three coding challenges in one report; a vague-scope take-home in another |
| How it is graded | One report says data-structure choices matter; Interview Query says reasoning and experience weigh more than algorithm difficulty |

Elastic's official stages are an application, a recruiter screen of about 30 minutes, department interviews of 45 to 90 minutes with a peer, hiring manager and leadership, a panel presentation for some roles, and a 60-to-90-minute technical assessment that may be an online skills test, a technical deep dive or a timed coding exercise with a proctor. Elastic's blog post of 16 July 2026 on AI in interviews says it uses AI monitoring tools and expects you to be able to explain your approach if you used AI.

### Sources

- [How we hire (Elastic)](https://www.elastic.co/careers/how-we-hire), read 2026-12-13, undated page: official stages; the technical assessment is 60 to 90 minutes for some positions and the page does not mention a take-home (it mentions an online skills assessment or a portfolio review)
- [Elastic's guide to AI in the interview process](https://www.elastic.co/blog/ai-guidelines-interview-process), read 2026-12-13, published 16 July 2026: AI monitoring tools in hiring; be ready to explain your approach; the article does not mention take-homes
- [Elastic interview reviews (Glassdoor listing)](https://www.glassdoor.com/Interview/Elastic-Interview-Questions-E751551.htm), read 2026-12-13 (search snippets only), May 2025 and undated reviews: Glassdoor interview reviews for Elastic, distributed systems engineer, report a Java take-home with three challenges and warn of vague scope; we could not confirm which review says which, so no review ID is cited
- [Elastic software engineer guide (Interview Query)](https://www.interviewquery.com/guides/elastic-software-engineer), read 2026-12-13 (search snippet only; page returned 429 when fetched), undated: practical round and grading hints

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/elastic-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

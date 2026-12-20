---
company: Abridge
slug: abridge
reported_format: "No public report of a software engineer take-home; a new-grad online assessment (three Python tasks, snippet only) and a product manager take-home are reported"
time_box: "unknown for software engineers"
last_reviewed: 2026-12-13
---

# Abridge take-home assignment

## Practice assignment

*No public take-home has been reported for Abridge; this is a practice task in the style of its interviews.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/abridge](https://thita.ai/take-home-assignments/abridge?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

Build a small command-line tool that turns a plain-text supplier order email into structured data. Lines may be item lines of the form `<qty> x <name> @ <unit price>` (for example `3 x blue pens @ 1.20`), lines containing email addresses, sentences about payment deadlines, or anything else. The output is a JSON document. Use only the standard library and rules you write yourself.

### Requirements

1. Parse line by line, tolerating blank lines, extra whitespace and unrecognised lines (kept under `other`).
2. Produce `items` (each with the verbatim `raw` line, `qty`, `name` and `unit_price`), `emails` (every address, deduplicated, in first-mention order) and `deadlines` (sentences containing "due" or "pay by").
3. Include `kind_share`: the share of non-blank lines that are item lines and that are other lines, each a number between 0 and 1.
4. Include a clearly separate `computed` object with the order total, using `Decimal`, never `float`.
5. Never invent content: every string outside `computed` must appear verbatim in the input. Write a test that enforces it.
6. A README with how to run it, its limits and what a real system would need that yours does not.

### Stretch goals

- Handle an item split across two lines (the name on one, the quantity and price on the next).
- Add a `--redact` flag that replaces email addresses in all output.
- Write a property test for the verbatim rule using random inputs.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Rules behave on messy input; the verbatim guarantee holds |
| Design | Parsing, extraction and output separated and testable |
| Tests | Odd inputs: empty file, one line, repeated email, a price with no quantity |
| Communication | Clear about limits and about what is computed rather than extracted |

### Time box

Three hours.

### How to submit to yourself

There is no starter for this company. Create your own `tests/` folder and run `python3 -m unittest discover -s tests -v`. Self-check cases to include:

- an empty input returns empty lists and `kind_share` of 0 for both kinds;
- the same email twice appears once;
- a sentence containing "due" is captured exactly as written;
- an unrecognised line does not crash;
- the verbatim-substring test passes on all your fixtures.

## How to stand out

1. Ask the recruiter what the engineering assessment looks like. Public reports do not say, and the invitation is the only reliable source.
2. Practise timed Python on a shared editor like CoderPad, since the one engineering assessment we found used that style.
3. Write short, readable functions with tests. Basic problems are reported, so the difference is likely made in clarity and edge cases.
4. Show care for correctness: never fabricate, say what your code cannot do, and separate computed values from extracted ones.
5. Know a little about the company's domain (ambient clinical documentation) so your examples are sensible, but do not claim product knowledge you lack.
6. Be ready to discuss evaluation of language-model output if the role touches it; the Exponent loop report mentions evaluation in its agentic design round.
7. Ask which language the screen uses; we found no confirmed answer.

## What candidates report

We found no public report of a take-home for Abridge software engineering roles as of December 2026. The closest evidence is a new-grad online assessment, short engineering loop reports with no take-home, and a take-home for a product manager role. The practice assignment below is generic and labelled as such.

| | |
|---|---|
| Roles | Software engineer new grad (online assessment); software engineers in Exponent reports (no take-home mentioned); product manager (take-home, a different role) |
| Stack | Not stated in anything we could read |
| Time box | Unknown |
| Deliverable | Unknown for engineers |
| How it is graded | Unknown |

**What exists.** A PracHub write-up of a new-grad software engineer loop (a search snippet; PracHub returned 403 to us) describes an online assessment on CoderPad with three fairly basic Python problems, one of them counting word frequencies, and a follow-up. On Exponent (now Aced), a Software Engineer report dated September 2026 describes a basic task plus a follow-up in a two-round process, and a Senior Software Engineer, Generative AI report dated April 2026 describes a recruiter call, a hiring-manager interview and three technical interviews (coding, system design, agentic system design) with no take-home. The same site has a product manager report, about seven months old when we read it, that includes a take-home project. A TechInterview guide (undated) lists a recruiter call, a 60-minute live coding screen, design, a craft round and a values round, and does not mention a take-home.

**What does not exist (as far as we found).** No source describing an engineering take-home, its time limit or its grading. We will not guess. If your invitation contains one, treat the invitation as the only authority.

### Sources

- [Abridge new-grad software engineer interview (PracHub)](https://prachub.com/interview-experiences/abridge-new-grad-software-engineer-interview-experience-three-python-tasks-and-an-update-order-follow-up), seen via search 2026-12-13, page returned 403 so snippet only, undated: three Python tasks in an online assessment on CoderPad
- [Abridge senior product manager interview (Exponent, now Aced)](https://www.tryexponent.com/experiences/abridge-senior-product-manager-interview-3ef86e), read 2026-12-13, about seven months old: a take-home for a PM role, not engineering; the same page lists a Software Engineer report from September 2026 and a Senior Software Engineer, Generative AI report from April 2026 with no take-home
- [What the Abridge engineering interview is really like (TechInterview)](https://www.techinterview.org/post/3233477138/abridge-engineering-interview/), read 2026-12-13, undated: third-party stage table (recruiter, live coding, design, craft, values) with no take-home; unverified

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/abridge-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

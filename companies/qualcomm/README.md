---
company: Qualcomm
slug: qualcomm
reported_format: "Mixed and role-dependent: an online assessment, then (for some roles) a take-home, including one report of a 24-hour take-home exam for a deep learning role"
time_box: "Unknown for most; one report says 24 hours to return a take-home"
last_reviewed: 2026-12-13
---

# Qualcomm take-home assignment

## Practice assignment

*Practice task modelled on what candidates report about this take-home from different sources; written fresh to avoid NDA issues.*

<!-- SOLUTION:START -->
**Worked solution** (the approach, tested code, diagrams and review-call questions; on Thita.ai paid plans): [thita.ai/take-home-assignments/qualcomm](https://thita.ai/take-home-assignments/qualcomm?utm_source=github&utm_medium=company_readme&utm_campaign=take_homes_solutions)
<!-- SOLUTION:END -->

### Problem statement

A radio sends a byte stream made of frames. Each frame is a two-byte sync marker, a one-byte type, a two-byte big-endian payload length, the payload and a checksum byte (the XOR of the type, length and payload bytes). Bytes can be dropped or corrupted in transit. Write a decoder that is fed arbitrary chunks of bytes and yields valid frames, recovering after damage.

### Requirements

1. `Decoder.feed(chunk: bytes) -> list[Frame]` accepts chunks of any size, including one byte at a time, and returns frames completed by that chunk.
2. A frame with a bad checksum is dropped and the decoder resyncs by searching for the next sync marker, without losing a valid frame that began inside the bad one.
3. A declared payload length above a configurable maximum is treated as corruption, not as a reason to wait forever.
4. Counters for frames decoded, checksum failures, resync events and bytes discarded.
5. Tests that split the same stream at every possible boundary and expect identical output.

### Stretch goals

- A second frame type that carries a sequence number, with a report of gaps.
- A fixed-size internal buffer, with a stated policy when it overflows.
- A fuzz test with a seeded random generator that flips bytes.

### Evaluation rubric

| Area | What a strong submission shows |
|---|---|
| Correctness | Same output however the stream is chunked; no lost frame after a corrupt one |
| Robustness | Bad lengths and truncated input never hang or crash the decoder |
| Design | A small state machine or buffer scan that is easy to read |
| Tests | Boundary splitting, resync inside a corrupt frame, counter checks |
| Communication | Notes explain the resync choice and the buffer limit |

### Time box

Three hours.

### How to submit to yourself

No starter for this one. Create a `tests/` folder, use `unittest` with the standard library only and run `python3 -m unittest discover -s tests -v`. Then explain your resync rule out loud in two minutes, since a presentation stage is reported for some roles.

## How to stand out

1. Ask the recruiter which language and tools the take-home allows. Reports span Python and C++, and you should not guess.
2. Test with every split point of the input. Chunk-boundary bugs are the classic failure in stream decoders.
3. Treat the length field as untrusted input and cap it; say why in the notes.
4. Keep a short list of what the decoder does not handle, such as escape bytes or a second checksum.
5. If your role has a project presentation, prepare a five-minute walk through a past project with one number you measured and how you measured it.
6. For the online assessment, practise timed medium problems in the language you will be asked for.

## What candidates report

Qualcomm candidates describe very different processes depending on team and country. A take-home appears in a few reports, always without enough detail to reconstruct it. This page says so and offers an original practice task in the spirit of a chip and modem company: decoding binary frames reliably.

| | |
|---|---|
| Roles | A software engineering internship in Seoul (2024) and a deep learning software engineer role (2024), per anonymous reports |
| Stack | Unknown for the take-home; the deep learning candidate says the live questions were Python and had little to do with deep learning |
| Time box | One report says a take-home had to be returned within 24 hours; the internship report gives no time |
| Deliverable | Unknown |
| How it is graded | Unknown |

The internship report lists the sequence as an online assessment, a phone call with a LeetCode-medium style problem, a take-home assignment, a presentation about past projects and four or five online coding sessions. The deep learning report lists an online coding test, a 24-hour take-home exam and a video interview with easy to medium Python questions. Both come from search snippets and a search summary; we did not open the full reports. Other older Glassdoor pages mention C++ questions and a presentation stage in some regions, which are not take-homes.

### Sources

- [Software engineer internship, Seoul, April 2024 (per URL), Jointaro](https://www.jointaro.com/interviews/companies/qualcomm/experiences/software-engineerinternship-seoul-april-1-2024-accepted-offer-positive-9c6cd21a), read 2026-12-13 (search snippet only; page not opened): online assessment, phone call, a take-home, a project presentation, then coding sessions
- [Glassdoor interview listing, Qualcomm](https://www.glassdoor.com/Interview/Qualcomm-Interview-Questions-E640.htm), reviews undated in snippets (the deep learning report is from 2024), seen via search December 2026, read 2026-12-13 (snippets only, page returned 403; the search summary attributed a 24-hour take-home for a deep learning role to the Qualcomm Glassdoor pages and we did not verify which review): online test, 24-hour take-home, Python questions; older reviews mention C++ questions and presentation stages in some offices

---

Read the full write-up on the [thita.ai blog](https://thita.ai/blog/take-homes/qualcomm-take-home-assignment?utm_source=github&utm_medium=readme&utm_campaign=take_homes).
Practise the review call with an [AI interviewer](https://thita.ai/ai-interview?utm_source=github&utm_medium=readme&utm_campaign=take_homes).

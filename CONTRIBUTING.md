# Contributing

Thanks for helping. This repo is only useful if it stays honest, so the rules are strict and short.

## Add or correct a reported take-home

1. Open an issue with the **Report a take-home** template, or send a pull request that edits
   `companies/<slug>/README.md`.
2. Every claim in "What candidates report" needs a **source**: a public URL and the date you read it
   (`YYYY-MM-DD`). Candidate write-ups, official engineering blogs, and forum threads all count. "A friend told me"
   does not; put it in the issue and we will mark it unverified.
3. Write it in **your own words**. Describe the shape of the task (topic, time box, stack, deliverable, how it was
   graded), never the text of it.
4. **Never paste** anything marked confidential, covered by an NDA, or that looks like it should be. Do not paste
   proprietary datasets, private repo links or answer keys. We will remove such submissions.
5. If you do not know a detail, write "unknown". Do not guess.

## Add a company

Copy `companies/_TEMPLATE/` to `companies/<slug>/` (lowercase, hyphens), fill every section, then run:

```
python3 scripts/build_index.py
```

The practice assignment must be **your own original task** in the style the company reportedly uses. Do not adapt
or transcribe a real prompt.

## Starters

A `starter/` folder is optional and uses Python 3 with the standard library only. `make test` must pass on a fresh
clone (the shipped tests cover the baseline; stretch goals are skipped unless `STRETCH=1`).

## Licence

By contributing you agree that your contribution is released under the MIT licence in `LICENSE`.

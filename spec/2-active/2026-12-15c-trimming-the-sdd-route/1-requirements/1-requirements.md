---
created: 2026-12-15
updated: 2026-12-15
---

# Trimming The Sdd Route

## Motivation

The sdd skill runs every feature through requirements, design, build and three reviews. A one-line change gets the same route as a new subsystem, so the documents cost more than the change. The model can tell the difference once the requirements are written, and today it has no way to say so.

## In Scope

- Requirements are always written.
- After them, the model sizes the feature and suggests skipping any later stage or document that would add nothing: the design, the acceptance criteria, the design's stage review. One line naming what to skip and why, then it waits for a yes.
- The build's review always runs. The model never suggests skipping it.
- The model suggests and the user decides. Nothing is skipped on the model's judgement alone.
- A build that hits a decision the requirements did not settle, or spreads past one package, stops and writes the design it skipped.
- One scale for size. The glossary's test for a simple feature and the new test for a small one are the same list read at two thresholds, not two lists.
- A build with no design still has an order to follow, notes to write and a spec to be reviewed against, each stated.
- The index tells a skipped stage from one still owed.

## References

### Task

- [2-acceptance-criteria.md](2-acceptance-criteria.md) - open when checking the built skill by hand
- [3-decisions.md](3-decisions.md) - open when asking why the build's review is never skipped
- skills/sdd/references/1-requirements/workflow.md - step 6 sizes the feature today, and is where the suggestion goes
- skills/sdd/references/3-build/build-workflow.md - steps 2 and 5 assume a design: its build order and departures from it
- skills/code-review/references/self-review-template.md - the Design delta check compares the code against a design doc
- skills/sdd/references/review-notes-format.md - the index status table, which has "no" and a date but no "skipped"

### Project

- [tightening the sdd skill](../../2026-12-15b-tightening-the-sdd-skill/index.md) - open when an edit here meets a finding there: it is built first and rewrites the same files

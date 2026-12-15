---
created: 2026-12-15
updated: 2026-12-15
---

# Trimming The Sdd Route

## Motivation

The sdd skill runs every feature through requirements, design, build and three reviews. A one-line change gets the same route as a new subsystem, so the documents cost more than the change. The model can tell the difference once the requirements are written, and today it has no way to say so.

## In Scope

- Requirements and their acceptance criteria are always written.
- After the acceptance criteria, at sizing and before the requirements review, the model suggests skipping the design and its stage review where they would add nothing. One line naming what to skip and why, then it waits for a yes.
- That wait is one more stop the requirements stage is allowed, and SKILL.md's stop rule names it.
- The build's review always runs. The model never suggests skipping it.
- The model suggests and the user decides. Nothing is skipped on the model's judgement alone.
- A build that hits a decision the requirements did not settle, or spreads past one package, stops and writes the design it skipped.
- One scale for size, in packages; in this repo a skill is one package. The glossary's test for a simple feature and the new test for a small one are the same list read at two thresholds, not two lists.
- A build with no design still has an order to follow, notes to write and a spec to be reviewed against, each stated. The build review takes the requirements as its spec where no design was written.
- The index tells a skipped stage from one still owed.

## References

### Task

- [2-acceptance-criteria.md](2-acceptance-criteria.md) - open when checking the built skill by hand
- [3-decisions.md](3-decisions.md) - open when asking why the build's review is never skipped, or why the acceptance criteria are always written
- skills/sdd/SKILL.md - the glossary's Simple feature test, the Build and Write Implementation Prompt triggers, and the Rules bullet allowing one further stop
- skills/sdd/references/1-requirements/workflow.md - step 6 sizes the feature today, and is where the suggestion goes; step 8 routes on the size
- skills/sdd/references/3-build/build-workflow.md - the opening paragraph and steps 2, 3 and 5 assume a design: reading it, its build order, fixing its files, and departures from it
- skills/sdd/references/review-workflow.md and skills/sdd/references/3-build/review-prompt-format.md - a parked build finding goes to 2-design/decisions.md
- skills/sdd/references/review-notes-format.md - Build Notes list departures from the design, and the index status table has "no" and a date but no "skipped"
- skills/code-review/SKILL.md - the spec_folder and Author's notes glossary entries, Self-Review steps 5 and 8, and its closing rules treat the design doc as the spec
- skills/code-review/references/self-review-template.md - assumes a design doc in six places: the opening line, coverage against its test plan, the Design delta and Unrequested edits checks, and two findings-only rules

### Project

- [tightening the sdd skill](../../2026-12-15b-tightening-the-sdd-skill/index.md) - open when an edit here meets a finding there: it is built first and rewrites the same files

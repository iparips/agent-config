---
created: 2026-09-16
updated: 2026-09-16
---

# Tasks

Three commits. The first two must land together to be coherent: the preflight
gains the rows, and the Rules line stops hardcoding what they now carry. Split
only so each reads as one change.

A skill has no test suite, so nothing here is verified by running it. The checks
are in [4-acceptance-criteria.md](4-acceptance-criteria.md) and each is a task
given to a fresh session.

## Commit 1: the preflight resolves the layout

- work_dir becomes relative to the repo root and keeps its STOP. Its ask changes
  with it: which folder this repo keeps artefacts in, not where a tree lives
- The skip line goes. With the work directory inside the repo there is no kind
  of artefact the preflight does not apply to, so it runs for every one
- The variable table gains sdd.work_lifecycle_stages and sdd.work_categories,
  each with its own absent-row behaviour in the column that already exists
- A sentence above the table states the precedence: a repo row beats a user row,
  a missing row takes its default and is mentioned once, and only a row whose
  absent-row column says STOP still stops

The precedence sentence is new information rather than a restatement. The
preflight reads both tables today without saying which wins, so a reader has had
to guess.

## Commit 2: the Rules line stops hardcoding a layout

- The path becomes the resolved spec root, with stages and categories under it
  where their rows say so
- The feature-folder contents stay. They are the artefact shape, which is the
  skill's own business rather than a project's
- Chronological numbering becomes the stage rule: a spec takes its number moving
  into the last stage, never on the way in. A project with no stages numbers as
  it does today

Both projects state the stage rule in their own words today, which is the
duplication that makes it the skill's to own.

## Commit 3: artifacts-directory.md becomes an example

- The tree is relabelled as what sdd.work_categories set to Changes,
  Investigations, Reviews and Discovery produces, rather than the only shape a
  non-repo tree can have
- Category Selection stays as written. Which category a piece of work belongs to
  is judgement no row can carry
- The Active folder is not renamed. That tree's lifecycle is its own

## Also In This Work

Nothing in either tree needs a Skill Inputs table for this to land: the defaults
mean both behave as they do now. Adding one to this repo, so the stage folders
are described rather than inferred, is worth doing next and is not part of these
three commits.

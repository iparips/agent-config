---
created: 2026-09-16
updated: 2026-09-16
---

# Design

## Goal

Make the work directory a path inside the repo and let two more rows describe
how the work is sliced, so the skill carries one tree shape rather than two.

## Behaviour Change

| Concern                       | Today                                           | New                                                |
|-------------------------------|-------------------------------------------------|----------------------------------------------------|
| work_dir                      | Absolute, outside any repo, STOP when absent    | Relative to the repo root, still STOP when absent  |
| The notes vault               | A second kind of tree with its own layout file  | A repo that sets categories                        |
| Preflight for a repo spec     | Skipped: the repo is the work directory         | Runs, like every other artefact                    |
| Lifecycle stages              | Not a concept the skill has                     | sdd.work_lifecycle_stages, defaulting to flat      |
| Categories                    | Defined in artifacts-directory.md, tracked only | sdd.work_categories, absent meaning none           |
| Two AGENTS.md levels disagree | Unstated                                        | The repo level wins                                |
| A layout row is missing       | No such row                                     | Its default, said once                             |
| Numbering a spec              | Chronological, on the way in                    | On the way into the last stage, where stages exist |

## Resolving A Layout

```mermaid
flowchart TB
    Start["A Workflow Needs The Spec Folder"]
    Repo["Repo-Level AGENTS.md Skill Inputs"]
    User["User-Level AGENTS.md Skill Inputs"]
    Default["The Row Default"]
    Root["Work Directory<br/>relative to the repo root"]
    Stages["Stage Folder<br/>sdd.work_lifecycle_stages"]
    Categories["Category Folder<br/>sdd.work_categories"]
    Folder["The Spec Folder"]

    Start --> Repo
    Repo -->|"row absent"| User
    User -->|"row absent"| Default
    Repo --> Root
    User --> Root
    Default --> Root
    Root --> Stages
    Stages -->|"absent: flat"| Folder
    Stages --> Categories
    Categories -->|"absent: no level"| Folder
    Categories --> Folder
```

Arrows: data flow (direction data moves).

Each row resolves through the same three steps, so a repo can set one and
inherit the rest.

## The Preflight

The skip line goes: with the work directory inside the repo, there is no kind of
artefact the preflight does not apply to. It runs for every one, and a task that
reads no tracker simply has no issues.fetch_command row to resolve.

The variable table gains two rows, each declaring its own absent-row behaviour
in the column that already exists for it.

| Variable                  | Read by        | When the row is absent |
|---------------------------|----------------|------------------------|
| sdd.work_lifecycle_stages | every workflow | no stage level         |
| sdd.work_categories       | every workflow | no category level      |

`<work_dir>` keeps its row and its STOP, and its description changes from an
absolute path to one relative to the repo root. Its ask changes with it: the
question is which folder this repo keeps artefacts in, not where the tree lives.

A sentence above the table states the precedence the mechanism never had: a repo
row beats a user row, and a missing row takes its default and is mentioned once.
Only a row whose absent-row column says STOP still stops, which is `<work_dir>`
alone.

## The Rules Line

Today's line hardcodes `spec/`, the feature-folder contents, and chronological
numbering. The contents stay: they are the artefact shape, which is the skill's
own business. The path and the numbering move.

- The path becomes the resolved `<work_dir>`, with stages and categories under
  it where their rows say so.
- The numbering becomes the stage rule: a spec takes its number moving into the
  last stage, never on the way in. A project with no stages numbers as it does
  today, which is what an absent row already means.

## Rewriting artifacts-directory.md

The file defines the only non-repo layout today. It becomes one worked example of
a categorised tree: the same folders, relabelled as what `sdd.work_categories`
set to `Changes, Investigations, Reviews, Discovery` produces.

Its Category Selection section stays as it is. Which category a piece of work
belongs to is judgement the rows cannot carry, and it is the part a reader still
needs after the layout is configurable.

Its `Active/` folder is not renamed. That tree's lifecycle is its own, and this
spec gives it a way to describe itself rather than a shape to adopt.

## Out Of Scope

- Per-stage categories, where one stage has categories and another does not. No
  project wants it, and a table row cannot express it. The assumption in
  3-decisions.md names a config file as the fallback if one ever does.
- Adding a Skill Inputs table to either tree. The defaults mean both behave as
  they do now, so each opts in when it wants to.

## References

- [2-requirements.md](2-requirements.md) - the repo-relative work directory, the two layout rows, and the precedence
- [3-decisions.md](3-decisions.md) - D1 on absence, D2 on precedence, D3 on defaulting rather than asking
- skills/sdd/SKILL.md:26-40 - the preflight, its skip line and the variable table
- skills/sdd/SKILL.md:52 - the Rules line holding the repo spec layout
- skills/sdd/references/artifacts-directory.md:1-45 - the tree that becomes an example
- skills/sdd/references/artifacts-directory.md:45-61 - Category Selection, which stays

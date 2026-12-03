---
created: 2026-09-16
updated: 2026-09-16
---

# Negotiating Spec Paths

## Motivation

The sdd skill carries two hardcoded layouts and no way for a project to describe
a third. A repo spec folder gets the shape written into the Rules section; a
tracked story gets the shape written into artifacts-directory.md. Neither is
configurable, and the preflight that would configure them says to skip itself
whenever the artefact lands in a repo.

So a repo cannot tell the skill where its specs live, what lifecycle folders it
slices them into, or whether it has categories at all. Both of the projects in
front of us disagree with what the skill assumes.

- This repo and obsidian-tyto slice by state into 1-upcoming, 2-active and
  3-archived, with changes sitting directly under a state folder. The skill
  knows nothing about state folders.
- The notes vault slices by category into Changes, Investigations, Reviews and
  Discovery, under a single Active folder. The skill treats this as the only
  shape a non-repo tree can have.

The two are not different kinds of tree. They are two repos that slice their
work differently, and the skill only thinks otherwise because `<work_dir>` is an
absolute path pointing outside whatever repo is in front of it.

## In Scope

### The work directory is a path inside the repo

`<work_dir>` becomes relative to the repo root, so it names a folder in the
checkout the agent is working in. The notes vault stops being a special tree and
becomes a repo like any other: it sets its own work directory and its own
categories, and the skill reads both the same way it reads this repo's.

It stays mandatory. A repo that has not said where its artefacts go is asked,
rather than guessed at: the skill would otherwise create a spec tree in a repo
that keeps its specs somewhere else entirely, and a wrong folder committed is
worse than a question.

This is what removes the second layout. There is one tree shape with optional
levels, not a repo shape and a vault shape.

### The layout is read rather than assumed

Two more rows join `<work_dir>` in the existing `## Skill Inputs` table, which
already resolves it alongside `issues.fetch_command` and `sdd.link_base`.

| Variable                  | Says                                  |
|---------------------------|---------------------------------------|
| sdd.work_lifecycle_stages | The lifecycle folders, in order       |
| sdd.work_categories       | The category folders under each stage |

A row is read from the user-level AGENTS.md or the repo-level one, and the repo
level wins: a user working mostly in one shape sets it once, and a repo that
disagrees is believed, since it is the thing being described.

The preflight stops skipping itself for repo specs, since there is no longer a
kind of artefact it does not apply to.

### One rule covers both shapes

An absent `sdd.work_categories` means specs sit directly under the stage folder,
which is this repo. A present one means a category layer under each stage, which
is the notes vault. That single rule replaces the second layout, so
artifacts-directory.md becomes an example of a categorised tree rather than the
definition of the only tree.

### Defaults cover the layout, not the location

A missing layout row takes its default and says so once. Only `<work_dir>` stops
and asks, as it does today.

- `<work_dir>` absent: STOP and ask which folder the repo keeps artefacts in.
- `sdd.work_lifecycle_stages` absent: specs sit flat under the work directory,
  which is what the skill does today.
- `sdd.work_categories` absent: no category layer.

An unconfigured repo is therefore asked once, and answers once. That is a
smaller cost than the alternative, where a default quietly creates a second spec
tree beside the one the repo already had.

### The stage transition becomes a skill rule

A spec takes its number moving into the last stage, never on the way in. Both
projects state this in their own docs today, in their own words, which makes it
a rule the skill should own rather than a convention each repo re-derives. A
repo with no stages has nothing to apply it to.

## Out of Scope

Renaming the notes vault's Active folder to a numbered stage. This spec gives it
a way to describe the shape it has rather than a new shape to adopt.

## References

### Task

- [skills/sdd/SKILL.md](../../../skills/sdd/SKILL.md) - open first: the two preflights, and the Rules line holding the repo spec layout
- [skills/sdd/references/artifacts-directory.md](../../../skills/sdd/references/artifacts-directory.md) - the categorised tree that becomes an example rather than the definition
- [AGENTS.global.md](../../../AGENTS.global.md) - has no Skill Inputs table yet, so this repo's rows create one

### Project

- [skills/manage-skill/SKILL.md](../../../skills/manage-skill/SKILL.md) - the portability rules this change exists to satisfy, and the Skill Input shape to copy

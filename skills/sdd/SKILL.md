---
name: sdd
description: >
  Spec Driven Development artefacts: requirements, the prompt handing them to a
  design session, design doc with unit tests, the prompt handing a finished spec
  to a building agent, and PR description. MUST load before writing any of the
  five, whether for a repo's own spec folder or for a tracked story. Triggers:
  "draft requirements", "write requirements", "refine requirements", "tidy up the
  requirements", "fetch requirements", a story URL or an issue key, "draft
  design", "write the design", "design doc", "spec this feature", "write a design
  prompt", "hand this to a design session", "are the requirements ready", "write a
  prompt for the fresh agent", "prompt for a clean session", "hand this spec to an
  agent", "draft a PR description", "write a PR description", "generate a PR
  description", "draft PR text".
---

# Spec Driven Development (SDD)

Each artefact has a format file under references/. Every artefact lives under <work_dir>/ in the repo being worked in, sliced by the lifecycle stages and categories that repo declares. The layout rules are in Rules; [references/artifacts-directory.md](references/artifacts-directory.md) shows an example tree.

## Glossary

- Context map - the References section of a requirements file: a link list (not a diagram) of the documents needed to work the story, each with a one-line "open when..." brief, grouped under Task, Project, Architecture. Format: [references/requirements-file-format.md](references/requirements-file-format.md).
- Decisions file - `3-decisions.md` in the spec folder: every open decision and every assumption, for both requirements and design. Replaces the Questions section in each. Format: [references/decisions-file-format.md](references/decisions-file-format.md).
- Acceptance criteria file - `4-acceptance-criteria.md` in the spec folder: the key checks a person runs by hand, and the only home for acceptance criteria. Format: [references/acceptance-criteria-format.md](references/acceptance-criteria-format.md).
- Design prompt - `0-prompt-design.md` in the spec folder: the block handing the design phase to a fresh session, written as the last step of Write Requirements. Format: [references/design-prompt-format.md](references/design-prompt-format.md).
- Implementation prompt - `0-prompt.md` in the spec folder: the block handing the build to a fresh session, written once the whole spec is done. Format: [references/implementation-prompt-format.md](references/implementation-prompt-format.md).
- Tracker - whatever issue system the story lives in; this skill never names one. The read command comes from `issues.fetch_command`, the issue key from the user or the branch name.
- Spec root - the folder a spec folder is created in, resolved from `<work_dir>` plus the stage and category levels the repo declares. Where a repo declares neither, the spec root is `<work_dir>` itself.

## Preflight: Resolve Skill Inputs

Read the repo-level and user-level AGENTS.md `## Skill Inputs` tables. A row matches when its Skill column is `sdd` or its Variable column is the variable name. Expand `~`. Multi-value rows carry `key=value` pairs.

A repo row beats a user row, so a repo that disagrees with the user's usual shape is believed. A row absent from both takes the default in the last column and is mentioned once. Only a row whose default says STOP stops, which is `<work_dir>` alone.

| Variable                  | Read by                    | When the row is absent                                                  |
|---------------------------|----------------------------|------------------------------------------------------------------------|
| <work_dir>                | every workflow             | STOP and ask, per the wording below                                     |
| sdd.work_lifecycle_stages | every workflow             | no stage level: spec folders sit directly under <work_dir>              |
| sdd.work_categories       | every workflow             | no category level                                                       |
| issues.fetch_command      | Write Requirements         | ask for the command before reading any tracker                          |

`<work_dir>` is relative to the root of the repo being worked in, so it names a folder in the checkout. Legacy fallback for it only: a `## Work Directory` heading with the path on the line below it. If neither source resolves, STOP and ask:

> "I need to know which folder this repo keeps its artefacts in. Please add a `sdd` / `<work_dir>` row to the `## Skill Inputs` table in the repo's AGENTS.md, or tell me the folder now and I'll add it."

## Preflight: Resolve Current Story Directory

When a workflow needs the active story directory and the user gave no explicit path:

1. Parse the issue key from the current git branch (`PROJ-1234-unsupported-fields` -> `PROJ-1234`).
2. Search the resolved spec root recursively for a directory named `<ISSUE-KEY>-*`.
3. One match: that is the story directory. Zero: STOP and ask where the story lives. Several: list them and ask which to use.

## Rules

- Spec layout: one folder per feature under the resolved spec root, which is `<work_dir>` plus a stage folder and a category folder where those rows are set. Inside: 1-index.md linking each file with a one-line description, 2-requirements.md, 3-decisions.md, 4-acceptance-criteria.md, 5-design-*.md, 6-unit-tests.md where the design's plan is broken out, 7-tasks-*.md, 0-prompt-design.md where a fresh agent will design it, and 0-prompt.md where a fresh agent will build it. Acceptance criteria sort above design because they verify the requirements; the design's unit tests sort below it because they verify the design. One feature per spec; a feature that grows sub-features splits into numbered folders, each with its own 1-index.md.
- Which stage new work goes into: a new spec goes into the second stage in `sdd.work_lifecycle_stages` (`2-active` in the example tree), since a request to spec something is for now. The first stage (`1-upcoming`) is the ideas stage, and the user may call it "ideas" rather than by its folder name. A new idea, which the user names as one for the future, goes there, and so does a spec the user parks, however far its documents got. Where the row lists a single stage, use it. Moving a spec between stages is the user's call, never a side effect of writing to it.
- Naming a spec folder: date-prefix it, `YYYY-MM-DD-<slug>`, with the date work started. A second spec begun the same day takes a letter, `2026-09-17a-`, `2026-09-17b-`; a lone spec for a date takes none. The name is then the same in every lifecycle stage, so moving a spec between stages is a move and never a rename.
- Never number a spec folder. A number has to say something a date does not, and the only candidate is shipping order, which is not known when the folder is made and changes when work ships out of the order it started. Numbering therefore means renaming, and a renamed folder breaks every link and citation pointing at it.
- Cite a spec by name, not by number. "archived spec 22" identifies nothing to a reader and goes stale on a rename; the slug says what the spec was about and survives.
- Check whether the target directory exists before creating it. Use `overwrite=true` when updating existing files.
- Verify every prerequisite in the repo, never from a tracker, status column, or proposal doc. Done means merged with the consuming version published: check branch state and the pinned dependency version. Prerequisites and blockers is optional; list only dependencies that still gate the work.
- [references/requirements-file-format.md](references/requirements-file-format.md) owns the optional-section rules; read it before writing or editing a requirements file. Never invent requirements the story does not carry. Acceptance criteria live in `4-acceptance-criteria.md`, so a requirements file carries none.
- Every artefact opens with YAML frontmatter carrying `created` and `updated` ISO dates (`YYYY-MM-DD`): both today on first write; later writes preserve `created` and advance `updated`.
- Diagrams are Mermaid; the mermaid skill owns their syntax. The text-generation skill owns prose and file length.

## Workflows

### Write Requirements

Triggers: "draft requirements", "write requirements", "refine requirements", "tidy up the requirements", "fetch requirements", "spec this feature", an issue URL, or an issue key.

An existing requirements file is the source. The user often pastes issue text into it, so read the tracker only on an explicit fetch, or when there is no file and no pasted content. When a file exists but looks thin, say what appears missing and ask before fetching.

1. Pick the location: a feature folder under the resolved spec root, per Rules. Where `sdd.work_categories` is set, pick the category too, per [references/artifacts-directory.md](references/artifacts-directory.md).
2. Only on an explicit fetch: run the `fetch` command from `issues.fetch_command` with the issue key substituted, directly, without loading a routing skill.
3. Write or reshape the requirements file to [references/requirements-file-format.md](references/requirements-file-format.md). Add nothing the story does not carry. Acceptance criteria the story carries go to `4-acceptance-criteria.md`, written after the decisions.
4. Write the open decisions and the assumptions into `3-decisions.md` under its Requirements section, per [references/decisions-file-format.md](references/decisions-file-format.md). Mark a decision blocking only where a wrong guess means rework.
5. Report gaps: missing sections, and scenarios too thin for a concrete Given, When, and Then.
6. Review the spec against Readiness For Design, below. Fix what you can; report what needs the user and stop before step 7 where anything blocking survives.
7. Write `0-prompt-design.md`, per [references/design-prompt-format.md](references/design-prompt-format.md). The requirements phase ends with the design phase handed over, since the context that knows which decisions are open and which code claims are worth re-checking is this session's, and it dies with it.

#### Readiness For Design

A fresh design session gets the spec files and nothing else. Run this before writing the handover, because a prompt cannot compensate for a spec that is not ready.

- Every blocking decision in `3-decisions.md` is resolved. An open non-blocking decision is fine and the prompt names it as the agent's to close; a blocking one means the design guesses, which is the rework the marker exists to prevent.
- Each scenario carries a concrete Given, When and Then. A scenario that names no observable outcome cannot be designed against or tested.
- In Scope names what changes, not only what the change achieves. A design session should not have to infer which behaviour is in play.
- Out of Scope carries the things a reasonable designer would otherwise pull in. An unstated exclusion gets designed.
- Every code claim in the References section still holds. A path or a class name that has moved since it was written sends the design somewhere that no longer exists.
- The acceptance criteria are the checks a person runs, not the ones a unit test will cover. The design writes the test plan, so a criteria file holding assertions leaves it nothing to do.

Say plainly which of these the spec meets and which it does not. A spec failing on something only the user can settle is reported and parked, not written around.

### Write Design

Triggers: "draft design", "write the design", "design doc".

1. Load the `code-generation` skill before naming any class, method or constant the design introduces, and its language reference for the target repo. The New interfaces section states signatures, so the design picks the building block and the name; a name invented here is the one the builder implements and the reviewer inherits. Grep the repo for the shape each new type resembles and take that name.
2. Target file: `5-design-<topic>.md` in the spec folder, or the next free numeric prefix where the folder already numbers differently.
3. Follow [references/design-conventions.md](references/design-conventions.md), which mandates one combined behaviour sequence diagram carrying today's and the proposed behaviour.
4. Add the design's open decisions and assumptions to `3-decisions.md` under its Design section. A design that tables options without choosing one has an open decision, and a fresh session cannot start on it.
5. Revisit `4-acceptance-criteria.md`, per [references/acceptance-criteria-format.md](references/acceptance-criteria-format.md). A check the design's unit-test plan now covers comes out, since the file holds only what a person must run by hand.
6. Review the spec against Readiness For Build, below. Fix what you can; report what needs the user and stop before step 7 where anything blocking survives.
7. Write `0-prompt.md`, per Write Implementation Prompt. The design phase ends with the build handed over, for the same reason the requirements phase ends with the design handed over: the session that knows which code claims are shaky is this one.

#### Readiness For Build

A fresh build session gets the spec files and nothing else. Run this before writing the handover.

- Every decision in `3-decisions.md` is resolved or named non-blocking. A decision the design closed carries its answer, not only its options table.
- Every assumption you could check against the code has been checked, and the checked ones are gone from the file. What remains is either uncheckable before the build or a claim the prompt names to verify.
- New interfaces cover every type, method and constructor parameter the change adds, and say where each existing construction site gets the new argument. A construction site nobody named is where the build stalls.
- The unit-test plan has a heading for every production method the design changes, and names the test file each lands in.
- The build order is stated, in a tasks file or in the prompt, with each commit green on its own.
- Every doc the change makes stale, such as an architecture page, carries its replacement text in the design.
- The index lists every file in the folder, and each spent handover says it is spent.
- Every file sits within the text-generation skill's length limit.

Say plainly which of these the spec meets and which it does not.

### Write Implementation Prompt

Triggers: "write a prompt for the fresh agent", "prompt for a clean session", "hand this spec to an agent", or finishing a spec that another session will build.

This hands over the build, and is the last step of Write Design. Handing over the design is step 7 of Write Requirements, which writes a different file to a different format; a request arriving while the spec has no design doc is usually that one.

Write `0-prompt.md` in the spec folder, per [references/implementation-prompt-format.md](references/implementation-prompt-format.md).

1. Read the tasks file for the build order, since the reading order is derived from it: what to read up front, and what to defer to the commit that needs it. A change too small for a tasks file states its commits in the prompt.
2. Re-check the spec's claims about code before naming which to verify. A claim you can confirm now is not worth the agent's time; one that rests on a signature or a construction site is.
3. Cut anything the spec already says. The format file owns that test.

### Write PR Description

Triggers: "draft a PR description", "write a PR description", "generate a PR description", "draft PR text", "PR overview".

Write `4-pr-description.md` (or the user's path) per [references/pr-description-format.md](references/pr-description-format.md).

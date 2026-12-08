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
  prompt", "hand this to a design session", "are the requirements ready", "is the
  design ready to build", "review the requirements", "review the design", "write a
  prompt for the fresh agent", "prompt for a clean session", "hand this spec to an
  agent", "draft a PR description", "write a PR description", "generate a PR
  description", "draft PR text".
---

# Spec Driven Development (SDD)

Each artefact has a format file under references/. Every artefact lives under <work_dir>/ in the repo being worked in, sliced by the lifecycle stages and categories that repo declares. The layout rules are in Rules; [references/artifacts-directory.md](references/artifacts-directory.md) shows an example tree.

## Glossary

- Context map - the References section of a requirements file: a link list (not a diagram) of the documents needed to work the story, each with a one-line "open when..." brief, grouped under Task, Project, Architecture. Format: [references/requirements/requirements-format.md](references/requirements/requirements-format.md).
- Decisions file - `3-decisions.md` in the spec folder: every open decision and every assumption, for both requirements and design. Replaces the Questions section in each. Format: [references/decisions-file-format.md](references/decisions-file-format.md).
- Acceptance criteria file - `4-acceptance-criteria.md` in the spec folder: the key checks a person runs by hand, and the only home for acceptance criteria. Format: [references/requirements/acceptance-criteria-format.md](references/requirements/acceptance-criteria-format.md).
- Design prompt - `0-prompt-design.md` in the spec folder: the block handing the design phase to a fresh session, written as the last step of Write Requirements. Format: [references/requirements/design-prompt-format.md](references/requirements/design-prompt-format.md).
- Implementation prompt - `0-prompt.md` in the spec folder: the block handing the build to a fresh session, written once the whole spec is done. Format: [references/design/implementation-prompt-format.md](references/design/implementation-prompt-format.md).
- Tracker - whatever issue system the story lives in; this skill never names one. The read command comes from `issues.fetch_command`, the issue key from the user or the branch name.
- Stage - requirements, design or build. Each ends with a stage review, and on a complex feature with a handover to the next stage's session.
- Simple feature - one whose stages run in a single session, pausing only for the user's decisions. Sized at Write Requirements step 5.
- Stage review - a fresh reviewer in a subagent reading the stage's output against its checklist, with the author verifying and fixing what it finds. See Review A Stage.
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
- [references/requirements/requirements-format.md](references/requirements/requirements-format.md) owns the optional-section rules; read it before writing or editing a requirements file. Never invent requirements the story does not carry. Acceptance criteria live in `4-acceptance-criteria.md`, so a requirements file carries none.
- Every artefact opens with YAML frontmatter carrying `created` and `updated` ISO dates (`YYYY-MM-DD`): both today on first write; later writes preserve `created` and advance `updated`.
- Handing over a complex feature's stage: once its review is ready, commit the spec folder alone, then start the next stage's session on the prompt file just written, per the user's instructions for starting one. Say so in the stage's report rather than asking first.
- Diagrams are Mermaid; the mermaid skill owns their syntax. The text-generation skill owns prose and file length.
- Decisions reach the user through `3-decisions.md`, never inline. Write every open decision there with its recommendation, then stop once per stage and name the file and the decision numbers, without restating them. Take the answers from the chat or the file, and record each in the file. A non-blocking decision left unanswered takes the recommendation, recorded as taken by default.

## Workflows

### Write Requirements

Triggers: "draft requirements", "write requirements", "refine requirements", "tidy up the requirements", "fetch requirements", "spec this feature", an issue URL, or an issue key.

Read first: every file in `references/requirements/`, and [references/decisions-file-format.md](references/decisions-file-format.md). The steps below say when each applies.

An existing requirements file is the source. The user often pastes issue text into it, so read the tracker only on an explicit fetch, or when there is no file and no pasted content. When a file exists but looks thin, say what appears missing and ask before fetching.

1. Pick the location: a feature folder under the resolved spec root, per Rules. Where `sdd.work_categories` is set, pick the category too, per [references/artifacts-directory.md](references/artifacts-directory.md).
2. Only on an explicit fetch: run the `fetch` command from `issues.fetch_command` with the issue key substituted, directly, without loading a routing skill.
3. Write or reshape the requirements file to [references/requirements/requirements-format.md](references/requirements/requirements-format.md). Add nothing the story does not carry. Acceptance criteria the story carries go to `4-acceptance-criteria.md`, written after the decisions.
4. Write the open decisions and the assumptions into `3-decisions.md` under its Requirements section, per [references/decisions-file-format.md](references/decisions-file-format.md). Mark a decision blocking only where a wrong guess means rework.
5. Size the feature. It is simple when all of these hold: no blocking decision survives the user's answers, the change stays inside one package, no interface between packages changes, and nothing rests on an external API or platform behaviour the code does not already exercise. Anything else, or any doubt, is complex. Say which, and why, in one line.
6. Run Review A Stage, which reviews the spec in a subagent against [references/requirements/review.md](references/requirements/review.md). Stop and ask where anything blocking survives.
7. Simple: go straight on to Write Design in this session, with no handover prompt. Complex: write `0-prompt-design.md`, per [references/requirements/design-prompt-format.md](references/requirements/design-prompt-format.md), then hand over per Rules. The context that knows which decisions are open and which code claims are worth re-checking is this session's, and it dies with it.

### Write Design

Triggers: "draft design", "write the design", "design doc".

Read first: every file in `references/design/`, and [references/decisions-file-format.md](references/decisions-file-format.md). The steps below say when each applies.

1. Load the `code-generation` skill before naming any class, method or constant the design introduces, and its language reference for the target repo. The New interfaces section states signatures, so the design picks the building block and the name; a name invented here is the one the builder implements and the reviewer inherits. Grep the repo for the shape each new type resembles and take that name.
2. Target file: `5-design-<topic>.md` in the spec folder, or the next free numeric prefix where the folder already numbers differently.
3. Follow [references/design/design-format.md](references/design/design-format.md), which mandates one combined behaviour sequence diagram carrying today's and the proposed behaviour.
4. Add the design's open decisions and assumptions to `3-decisions.md` under its Design section. A design that tables options without choosing one has an open decision, and a fresh session cannot start on it.
5. Revisit `4-acceptance-criteria.md`, per [references/requirements/acceptance-criteria-format.md](references/requirements/acceptance-criteria-format.md). A check the design's unit-test plan now covers comes out, since the file holds only what a person must run by hand.
6. Run Review A Stage, which reviews the spec in a subagent against [references/design/review.md](references/design/review.md). Stop and ask where anything blocking survives.
7. Simple: build it in this session, following the design's build order, then run Review A Stage for the build. Complex: write `0-prompt.md`, per Write Implementation Prompt, then hand over per Rules, for the same reason the requirements phase hands over: the session that knows which code claims are shaky is this one.

### Review A Stage

Triggers: the end of Write Requirements, Write Design or a simple feature's build, "are the requirements ready", "is the design ready to build", "review the requirements", "review the design".

The author does not run the checklist first. Their context is full of the writing and anchored on what they meant, so they miss what a fresh reader trips on; a reviewer in a subagent reads the spec cold.

1. Pick the stage: requirements or design, whose checklist is `references/<stage>/review.md`. A build has no checklist here: the code-review skill's Self-Review workflow is its review.
2. Start a reviewer in a subagent with [references/review-prompt.md](references/review-prompt.md), its placeholders filled and nothing else added.
3. Verify each finding against the files before acting on it, since a reviewer's mistakes come back as confident as its findings. Fix the real ones.
4. Run the reviewer again only where a fix changed the spec's shape, and stop after two rounds.
5. Report the verdict, what the reviewer found, and what you fixed or rejected. Do not end a stage without this report.

### Write Implementation Prompt

Triggers: "write a prompt for the fresh agent", "prompt for a clean session", "hand this spec to an agent", or finishing a spec that another session will build.

This hands over the build, and is the last step of Write Design. Handing over the design is step 7 of Write Requirements, which writes a different file to a different format; a request arriving while the spec has no design doc is usually that one.

Write `0-prompt.md` in the spec folder, per [references/design/implementation-prompt-format.md](references/design/implementation-prompt-format.md).

1. Read the tasks file for the build order, since the reading order is derived from it: what to read up front, and what to defer to the commit that needs it. A change too small for a tasks file states its commits in the prompt.
2. Re-check the spec's claims about code before naming which to verify. A claim you can confirm now is not worth the agent's time; one that rests on a signature or a construction site is.
3. Cut anything the spec already says. The format file owns that test.

### Write PR Description

Triggers: "draft a PR description", "write a PR description", "generate a PR description", "draft PR text", "PR overview".

Write `4-pr-description.md` (or the user's path) per [references/pr-description-format.md](references/pr-description-format.md).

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
  design ready to build", "review the requirements", "review the design", "review
  the build", "write a prompt for the fresh agent", "prompt for a clean session", "hand this spec to an
  agent", "draft a PR description", "write a PR description", "generate a PR
  description", "draft PR text".
---

# Spec Driven Development (SDD)

Each artefact has a format file under references/, in the folder of the stage that writes it; files shared across stages sit at its top. Every artefact lives under <work_dir>/ in the repo being worked in, sliced by the lifecycle stages and categories that repo declares. The layout rules are in Rules; [references/artifacts-directory.md](references/artifacts-directory.md) shows an example tree.

## Glossary

- Context map - the References section of a requirements file: a link list (not a diagram) of the documents needed to work the story, each with a one-line "open when..." brief, grouped under Task, Project, Architecture.
- Stage folder - `1-requirements/`, `2-design/` or `3-build/` in a spec folder: every file the stage writes, its prompt and its review included.
- File names - this skill names a spec's files without their number prefix, and its stage folders as they sit in a spec holding all three, as `2-design/decisions.md`. On disk each carries the number Rules give it, such as `2-design/5-decisions.md`, or `1-design/5-decisions.md` in a sub-spec with no requirements stage.
- Decisions file - `decisions.md` in the requirements and design stage folders: every open decision and every assumption that stage raised. Replaces the Questions section in each artefact. D numbers run on across both files, so each is unique in the spec.
- Review notes - `review.md` in each stage folder: what that stage's review found and the outcome of each finding. The spec's `index.md` mirrors them as a status table, so which stages were reviewed shows without opening them.
- Acceptance criteria file - `1-requirements/acceptance-criteria.md`: the key checks a person runs by hand, and the only home for acceptance criteria.
- Stage prompt - `prompt.md` in a stage folder: the block that starts that stage in a fresh session. `2-design/prompt.md` hands over a complex feature's design, `3-build/prompt.md` its build. `1-requirements/prompt.md` exists only where the requirements were themselves handed to a session, such as an idea picked up later. The build stage also holds `3-build/review-prompt.md`, which starts its review session.
- Tracker - whatever issue system the story lives in; this skill never names one. The read command comes from `issues.fetch_command`, the issue key from the user or the branch name.
- Stage - requirements, design or build. Each ends with a stage review, and on a complex feature with a handover to the next stage's session.
- Simple feature - one whose stages run in a single session, all but its build review, pausing only for the user's decisions. All of these hold: no blocking decision is open, the change stays inside one package, no interface between packages changes, and nothing rests on an external API or platform behaviour the code does not already exercise. Anything else, or any doubt, is complex.
- Stage review - the check that ends a stage, run by a reader who did not write it. For requirements and design, a reviewer in a subagent reads the spec against the stage's checklist. For a build, a review session of its own runs the code-review skill's Self-Review and fixes what it finds; the builder runs no review. See Review A Stage.
- Spec root - the folder a spec folder is created in: `<work_dir>` plus the stage and category levels the repo declares, or `<work_dir>` itself where it declares neither.

## Preflight: Resolve Skill Inputs

Read the repo-level and user-level AGENTS.md `## Skill Inputs` tables. A row matches when its Skill column is `sdd` or its Variable column is the variable name. Expand `~`. Multi-value rows carry `key=value` pairs.

A repo row beats a user row, so a repo that disagrees with the user's usual shape is believed. A row absent from both takes the default in the last column and is mentioned once. Only a row whose default says STOP stops, which is `<work_dir>` alone.

| Variable                  | Read by            | When the row is absent                                     |
|---------------------------|--------------------|------------------------------------------------------------|
| <work_dir>                | every workflow     | STOP and ask, per the wording below                        |
| sdd.work_lifecycle_stages | every workflow     | no stage level: spec folders sit directly under <work_dir> |
| sdd.work_categories       | every workflow     | no category level                                          |
| issues.fetch_command      | Write Requirements | ask for the command before reading any tracker             |

`<work_dir>` is relative to the root of the repo being worked in, so it names a folder in the checkout. Legacy fallback for it only: a `## Work Directory` heading with the path on the line below it. If neither source resolves, STOP and ask:

> "I need to know which folder this repo keeps its artefacts in. Please add a `sdd` / `<work_dir>` row to the `## Skill Inputs` table in the repo's AGENTS.md, or tell me the folder now and I'll add it."

## Preflight: Resolve Current Spec Folder

When a workflow needs the spec folder being worked on and the user gave no path:

1. Where the git branch carries an issue key (`PROJ-1234-unsupported-fields` -> `PROJ-1234`), search the spec root for a folder whose name contains it.
2. Otherwise take the spec folders in the second lifecycle stage, or in the spec root where the repo declares no stages.
3. One match: use it. None or several: list what was found and ask.

## Rules

- Spec layout: one folder per feature under the spec root, holding `index.md` and its stage folders, and nothing else at its top level. Create all three stage folders with the spec, or the requirements and sub-specs folders where it has sub-specs, and write every file straight into its stage folder; never at the top level to be moved later. [references/artifacts-directory.md](references/artifacts-directory.md) owns the tree. `index.md` links each file with a one-line description and carries the review status table. One feature per spec; a feature that grows sub-features keeps `1-requirements/` and replaces its design and build folders with `2-sub-specs/`, each sub-spec a folder with its own `index.md` and the stage folders it needs.
- Which stage new work goes into: a new spec goes into the second stage in `sdd.work_lifecycle_stages` (`2-active` in the example tree), since a request to spec something is for now. The first stage (`1-upcoming`) is the ideas stage, and the user may call it "ideas" rather than by its folder name. A new idea, which the user names as one for the future, goes there, and so does a spec the user parks, however far its documents got. Where the row lists a single stage, use it. Moving a spec between stages is the user's call, never a side effect of writing to it.
- Naming a spec folder: `YYYY-MM-DD-<slug>`, dated from when work started. A second spec begun the same day takes a letter, `2026-09-17a-`, `2026-09-17b-`; a lone one takes none. Never number one: shipping order is unknown when the folder is made, so a number means a later rename, and a rename breaks every link and citation. Cite a spec by its name for the same reason.
- Numbering inside a spec folder: the text-generation skill's Numbering rules decide which files and folders take a number. This skill adds only the order and what a spec does when it changes.
  - Stages run requirements, design, build. Within a stage: the prompt, then the stage's artefact, then the files supporting it, then decisions, then the review last. [references/artifacts-directory.md](references/artifacts-directory.md) gives each stage's order.
  - Sub-specs are numbered in the order planned when the spec splits, and keep those numbers if they ship in another order. A sub-spec numbers only the stage folders it has: one holding design and build has `1-design/` and `2-build/`.
  - A file that joins a folder takes its logical place, and the entries after it renumber. Repoint every link in the same change, and settle a stage's file set when the stage starts so that renames stay rare.
- Splitting a spec file past the text-generation skill's limit follows its Splitting Convention, with one exception. An artefact named after its own stage, the design in the design stage or the requirements in the requirements stage, never becomes a folder repeating the stage's name (`2-design/design/`). Its topic files sit in the stage folder itself, in the artefact's place: the first keeps the artefact's name, holds what the unsplit file opened with and links the rest, and the stage's later files renumber after them.
- Verify every prerequisite in the repo, never from a tracker, status column, or proposal doc. Done means merged with the consuming version published: check branch state and the pinned dependency version.
- Every artefact opens with YAML frontmatter carrying `created` and `updated` ISO dates (`YYYY-MM-DD`): both today on first write; later writes preserve `created` and advance `updated`.
- Decisions reach the user through the stage's `decisions.md`, never inline. Write every open decision there with its recommendation, then stop once per stage and name the file and the decision numbers, without restating them. Take the answers from the chat or the file, and record each in the file. A non-blocking decision left unanswered takes the recommendation, recorded as taken by default.
- Handing over a complex feature's stage: once its review says ready, write the next stage's prompt file, commit the spec folder alone, then start the next stage's session on that file, per the user's instructions for starting one. Title the session with the stage it starts, a hyphen, then the spec's short name: `Design - searching by date`, `Build - searching by date`, and `Build Review - searching by date` for a build's review session. Say so in the stage's report rather than asking first. The handover is this session's last act: change nothing in the checkout after it. A build, simple or complex, hands over before its review rather than after it: once its gate passes, on `3-build/review-prompt.md`, which the session that wrote the build prompt wrote, or a simple feature's own session writes at that moment.
- A method is named with its class wherever a spec file mentions it: ScopeFiles.isInScope, never a bare isInScope. That holds in prose, tables, task lists, test-plan headings, diagram notes and code comments. A spec must be scannable for a cold reader: a bare name sends them searching for its owner, and two classes often share one, as list and read do.
- Diagrams are Mermaid; the mermaid skill owns their syntax. The text-generation skill owns prose and file length.

## Workflows

### Write Requirements

Triggers: "draft requirements", "write requirements", "refine requirements", "tidy up the requirements", "fetch requirements", "spec this feature", an issue URL, or an issue key.

Read first: [requirements-format.md](references/1-requirements/requirements-format.md), [acceptance-criteria-format.md](references/1-requirements/acceptance-criteria-format.md) and [decisions-file-format.md](references/decisions-file-format.md).

An existing requirements file is the source. The user often pastes issue text into it, so read the tracker only on an explicit fetch, or when there is no file and no pasted content. When a file exists but looks thin, say what appears missing and ask before fetching.

1. Pick the location: a feature folder under the spec root, per Rules. Where `sdd.work_categories` is set, pick the category too, per [references/artifacts-directory.md](references/artifacts-directory.md).
2. Only on an explicit fetch: run the `fetch` command from `issues.fetch_command` with the issue key substituted, directly, without loading a routing skill.
3. Write or reshape `1-requirements/requirements.md`. Add nothing the story does not carry.
4. Write the open decisions and the assumptions into `1-requirements/decisions.md`. Where any decision is open, stop for the user's answers, per Rules.
5. Write `1-requirements/acceptance-criteria.md`, starting from any criteria the story carries.
6. Size the feature against the glossary's test for a simple one. Say which it is, and why, in one line.
7. Run Review A Stage for requirements.
8. Simple: go straight on to Write Design in this session. Complex: hand over per Rules, writing `2-design/prompt.md` per [prompt-format.md](references/2-design/prompt-format.md). The context that knows which decisions are open and which code claims are worth re-checking is this session's, and it dies with it.

### Write Design

Triggers: "draft design", "write the design", "design doc".

Read first: [design-format.md](references/2-design/design-format.md), [unit-tests-format.md](references/2-design/unit-tests-format.md) and [decisions-file-format.md](references/decisions-file-format.md).

1. Load the `code-generation` skill before naming any class, method or constant the design introduces, and its language reference for the target repo. The New interfaces section states signatures, so the design picks the building block and the name; a name invented here is the one the builder implements and the reviewer inherits. Grep the repo for the shape each new type resembles and take that name.
2. Write `2-design/design.md`. A design past the text-generation skill's file limit splits into topic files in `2-design/` itself, per Rules: after a `1-prompt.md`, `2-design.md`, then `3-interfaces.md` and the rest. Never a `2-design/design/` folder, and never several `design-<topic>.md` files side by side.
3. Write the design's open decisions and assumptions to `2-design/decisions.md`, numbering on from the last requirements decision, and stop for answers as in Write Requirements. A design that tables options without choosing one has an open decision, and a fresh session cannot start on it.
4. Revisit `1-requirements/acceptance-criteria.md`, per [acceptance-criteria-format.md](references/1-requirements/acceptance-criteria-format.md). A check the design's unit-test plan now covers comes out, since the file holds only what a person must run by hand.
5. Run Review A Stage for design.
6. Size a simple feature again, since the design now shows which packages and interfaces change. A complex one stays complex.
7. Simple: build it in this session, following the design's build order, then write `3-build/review-prompt.md` per [review-prompt-format.md](references/3-build/review-prompt-format.md) and hand over per Review A Stage step 1. Complex: hand over per Rules, writing both build prompts per Write Implementation Prompt.

### Review A Stage

Triggers: the end of Write Requirements, Write Design or a build, and a build's review session, "are the requirements ready", "is the design ready to build", "review the requirements", "review the design", "review the build".

The author does not run the checklist themselves. Their context is full of the writing and anchored on what they meant, so they miss what a fresh reader trips on; a reviewer in a subagent reads the spec cold, or a review session reads the build cold.

1. For a build, the building session runs none of these steps. Once the repo's gate passes, it writes its Build Notes per [review-notes-format.md](references/review-notes-format.md) and hands over per Rules on `3-build/review-prompt.md`. The review session runs the code-review skill's Self-Review in place of step 2, then steps 3 to 7, running the gate again after its last fix.
2. For requirements or design, start a reviewer in a subagent with [references/review-prompt.md](references/review-prompt.md), its placeholders filled and nothing else added.
3. Verify each finding against the files before acting on it, since a reviewer's mistakes come back as confident as its findings. Fix the real ones.
4. One round is the review. Do not run the reviewer again unless the user asks. Where a fix changed the spec's shape enough to want a second read, recommend one in the report and say why.
5. Record the review in the stage folder's `review.md` and the status table in `index.md`, per [review-notes-format.md](references/review-notes-format.md). For a build, Self-Review's findings and checks go in the Build Review section, not a file of their own. Every finding ends fixed, rejected or parked; none is left open.
6. Report the verdict, what the review found, and what you fixed or rejected. Do not end a stage without this report.
7. Once the fixes are in, the stage is ready unless a finding is parked for the user or a fix could not be made. Then the stage stops at the report: no next stage and no handover until the user settles what is left.

### Write Implementation Prompt

Triggers: "write a prompt for the fresh agent", "prompt for a clean session", "hand this spec to an agent", or handing over a complex feature's build.

A request arriving while the spec has no design doc is usually for the design prompt instead, which Write Requirements step 8 owns.

Write `3-build/prompt.md`, per [prompt-format.md](references/3-build/prompt-format.md), and `3-build/review-prompt.md` beside it, per [review-prompt-format.md](references/3-build/review-prompt-format.md).

1. Derive the reading order from the design's build order: what to read up front, and what to defer to the commit that needs it.
2. Re-check the spec's claims about code before naming which to verify. A claim you can confirm now is not worth the agent's time; one that rests on a signature or a construction site is.
3. Cut anything the spec already says. The format file owns that test.

### Write PR Description

Triggers: "draft a PR description", "write a PR description", "generate a PR description", "draft PR text", "PR overview".

Write `3-build/pr-description.md` (or the user's path) per [pr-description-format.md](references/3-build/pr-description-format.md).

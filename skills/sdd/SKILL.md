---
name: sdd
description: >
  Spec Driven Development artefacts: ideas for the future, large features laid out as projects, requirements, the prompt handing them to a design session, design doc with unit tests, the prompt handing a finished spec to a building agent, the build itself and its review, and PR description. MUST load before writing any of them, or building or reviewing a spec, whether for a repo's own spec folder or for a tracked story. Triggers: "start a project", "plan this project", "feature map", "delivery plan", "split this into features", "turn this spec into a project", "draft requirements", "write requirements", "refine requirements", "tidy up the requirements", "fetch requirements", a story URL or an issue key, "draft design", "write the design", "design doc", "spec this feature", "write a design prompt", "hand this to a design session", "review the project", "are the requirements ready", "is the design ready to build", "review the requirements", "review the design", "review the build", "build the spec", "build this design", "write the build prompt", "hand this spec to an agent", "draft a PR description", "write a PR description", "generate a PR description", "draft PR text", "PR overview", "add an idea", "capture an idea", "log an idea", "archive this", "archive the idea", "archive the spec".
---

# Spec Driven Development (SDD)

Each artefact has a format file under references/, in the folder of the stage that writes it; files shared across stages sit at its top. Every artefact lives under <work_dir>/ in the repo being worked in, sliced by the lifecycle stages and categories that repo declares. [references/artifacts-directory.md](references/artifacts-directory.md) owns the layout rules and shows an example tree.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- `<code_guidelines>`, `<unit_test_guidelines>` and `<build_reviewer>` - Skill Inputs; Preflight says what each holds.
- text-generation - prose and file length in every artefact.
- mermaid - every diagram.

## Glossary

- Stage folder - `1-requirements/`, `2-design/` or `3-build/` in a spec folder: every file the stage writes, its prompt and its review included.
- File names - this skill names a spec's files without their number prefix, and its stage folders as they sit in a spec holding all three, as `2-design/decisions.md`. On disk each carries the number it took when written, the next free one in its stage folder, such as `2-design/5-decisions.md`.
- Decisions file - `decisions.md` in the requirements and design stage folders: every open decision and every assumption that stage raised.
- Review notes - `review.md` in each stage folder: what that stage's review found and the outcome of each finding. The spec's `index.md` mirrors them in its `## Status` section, per [references/index-format.md](references/index-format.md).
- Acceptance criteria file - `1-requirements/acceptance-criteria.md`: the key checks a person runs by hand.
- Stage prompt - `prompt.md` in the design or build stage folder: the block that starts that stage in a fresh session.
- Tracker - whatever issue system the story lives in; this skill never names one. The read command comes from `issues.fetch_command`, the issue key from the user or the branch name.
- Stage - requirements, design or build. Each ends with its own review, Review Requirements, Review Design or Review Build, and on a complex feature with a handover to the next stage's session.
- Simple and small feature - two sizes on one scale, [references/feature-size.md](references/feature-size.md). A simple feature's stages run in a single session, all but its build review, pausing only for the user's decisions; a small feature's do too, and skip the design on the user's yes.
- Blocking - the marker on a decision the work cannot start without; [references/decisions-file-format.md](references/decisions-file-format.md) owns it.
- Gate - the command a build must pass before it is reviewed; Preflight says where a repo names it.
- Handoff to Review - `3-build/handoff-to-review.md`, the builder's handover to the review session; [references/3-build/handoff-to-review-format.md](references/3-build/handoff-to-review-format.md) owns it.
- Spec root - the folder a spec folder is created in: `<work_dir>` plus the stage and category levels the repo declares, or `<work_dir>` itself where it declares neither.
- Build spec - what a build follows and its review checks it against: the design, or the requirements and acceptance criteria where the user agreed to skip the design. Its decisions file is that stage's.

## Preflight: Resolve Skill Inputs

Resolve each input per the Skill Inputs section of the user-level AGENTS.md, which owns the lookup, the defaults and the ask for a required input.

| Variable                  | Holds                                                         | Read by                        | Required | Default                                                  |
|---------------------------|---------------------------------------------------------------|--------------------------------|----------|----------------------------------------------------------|
| work_dir                  | the folder this repo keeps its artefacts in                   | every workflow                 | yes      | -                                                        |
| sdd.work_lifecycle_stages | the lifecycle stage folders                                   | every workflow                 | no       | no stage level: spec folders sit directly under work_dir |
| sdd.work_categories       | the category folders                                          | every workflow                 | no       | no category level                                        |
| issues.fetch_command      | the command that reads the tracker                            | Write Requirements, on a fetch | yes      | -                                                        |
| code_guidelines           | the skill or doc holding the code rules                       | Write Design, Build            | no       | none, flagged per the note below                         |
| unit_test_guidelines      | the skill or doc holding the unit-test rules                  | Build                          | no       | none, flagged per the note below                         |
| repo_review_rules         | the doc holding the repo's own review rules                   | Build, Review Build            | no       | no repo rules: the build follows the guidelines alone    |
| build_reviewer            | the skill workflow that reviews a branch against a local spec | Review Build                   | no       | code-review skill § Self-Review My Own Branch            |

Where either guideline input is unset, tell the user once, at the step that would load it, that supplying one makes the design's names and the build's code and tests checkable, and that the build review's Rules check runs only against guidelines it is given. Then carry on without it.

Build and Review Build also read one repo declaration: the Gate bullet under a `## Review Tooling` heading in the repo's AGENTS.md, the command a build must pass before it is reviewed. Where a repo names none, say so once, run the check the build prompt names where it names one, and write `no gate declared` where the Handoff to Review names the gate.

`<work_dir>` is relative to the root of the repo being worked in, so it names a folder in the checkout. Legacy fallback for it only: a `## Work Directory` heading with the path on the line below it.

## Workflows

### Add An Idea

Triggers: "add an idea", "capture an idea", "log an idea", or something the user names as an idea for the future.

Read [references/lifecycle-workflow.md](references/lifecycle-workflow.md) § Add An Idea before the first step, and follow it.

### Archive

Triggers: "archive this", "archive the idea", "archive the spec", "move it to the archive".

Read [references/lifecycle-workflow.md](references/lifecycle-workflow.md) § Archive before the first step, and follow it.

### Write Project

Triggers: "start a project", "plan this project", "feature map", "delivery plan", "split this into features", "turn this spec into a project". Also any request to spec something that [references/feature-size.md](references/feature-size.md) sizes as a project, before Write Requirements.

Read [references/project/workflow.md](references/project/workflow.md) before the first step, and follow it.

### Write Requirements

Triggers: "draft requirements", "write requirements", "refine requirements", "tidy up the requirements", "fetch requirements", "spec this feature", an issue URL, or an issue key. Also "write a design prompt" and "hand this to a design session", which enter at step 8 and write the prompt whatever the feature's size.

Read [references/1-requirements/workflow.md](references/1-requirements/workflow.md) before the first step, and follow it.

### Write Design

Triggers: "draft design", "write the design", "design doc". Also "write the build prompt" and "hand this spec to an agent", which enter at step 8 and write the build prompts whatever the feature's size.

Read [references/2-design/workflow.md](references/2-design/workflow.md) before the first step, and follow it.

### Build

Triggers: a build prompt, "build the spec", "build this design", or a simple feature's design once its review says ready. Also a small feature's requirements, once their review says ready and the user has agreed to skip the design.

Read [references/3-build/workflow.md](references/3-build/workflow.md) before the first step, and follow it.

### Review A Stage

Triggers: the end of Write Project, Write Requirements or Write Design, "review the project", "are the requirements ready", "review the requirements", "is the design ready to build", "review the design", a build review prompt, "review the build".

Covers Review Project, Review Requirements, Review Design and Review Build. Read [references/review-workflow.md](references/review-workflow.md) before the first step, and follow it.

### Write PR Description

Triggers: "draft a PR description", "write a PR description", "generate a PR description", "draft PR text", "PR overview".

Write `3-build/pr-description.md` (or the user's path) per [pr-description-format.md](references/3-build/pr-description-format.md).

## Rules

- Where a spec goes, how to find the one being worked on, what its folder is named, and how its files are laid out, numbered and split: [references/artifacts-directory.md](references/artifacts-directory.md) owns all of it. Read it before creating or moving a spec file.
- Verify every prerequisite in the repo, never from a tracker, status column, or proposal doc. Done means merged with the consuming version published: check branch state and the pinned dependency version.
- Every artefact opens with YAML frontmatter carrying `created` and `updated` ISO dates (`YYYY-MM-DD`): both today on first write; later writes preserve `created` and advance `updated`.
- Decisions reach the user through the stage's `decisions.md`, never inline, each with its recommendation. Stop once per stage, naming the file and the decision numbers without restating them, and record each answer, from the chat or the file, in the file.
- [references/decisions-file-format.md](references/decisions-file-format.md) owns what an unanswered decision becomes. Two further stops are allowed: a small feature's suggestion to skip its design, which waits for a yes, and the findings a stage's review parks, each written as a blocking decision.
- Handing over a complex feature's stage: once its review says ready, write the next stage's prompt file, commit the spec folder alone, then start the next stage's session on that file, per the user's instructions for starting one. Say so in the stage's report rather than asking first.
- Title a handover's session with the stage it starts, a hyphen, then the spec's short name: `Design - searching by date`, `Build - searching by date`, and `Build Review - searching by date` for a build's review session.
- The handover is a session's last act: change nothing in the checkout after it.
- A spec in the active lifecycle stage runs on its own branch, named after its spec folder without the date: `searching-by-date` for `2026-12-09e-searching-by-date`. A project's branch leaves out `proj-` too. An idea stays on the default branch, and branches once it is promoted to a spec. The workflow making the spec's first commit creates the branch from the default branch, in the checkout or in the worktree the user asked for. Where the checkout already sits on a branch other than the default, as a CI run's does, that branch is the spec's. Where the tree holds changes the spec did not make, stop and ask before switching. Every stage commits there.
- A build, simple or complex, hands over before its review rather than after it. Once its gate passes, it commits the spec folder alone and starts the review session on `3-build/review-prompt.md`.
- A large feature is always laid out as a project, per [references/project/project-format.md](references/project/project-format.md), never as one spec with a long design or as sub-specs. Each of its work items, a feature or the enabling work one needs, is a spec of its own, on its own branch, named after its folder without the number.
- A method is named with its class wherever a spec file mentions it: ScopeFiles.isInScope, never a bare isInScope, in prose, tables, task lists, test-plan headings, diagram notes and code comments. A bare name sends a cold reader searching for its owner.

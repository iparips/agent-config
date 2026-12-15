---
name: sdd
description: >
  Spec Driven Development artefacts: requirements, the prompt handing them to a design session, design doc with unit tests, the prompt handing a finished spec to a building agent, the build itself and its review, and PR description. MUST load before writing any of them, or building or reviewing a spec, whether for a repo's own spec folder or for a tracked story. Triggers: "draft requirements", "write requirements", "refine requirements", "tidy up the requirements", "fetch requirements", a story URL or an issue key, "draft design", "write the design", "design doc", "spec this feature", "write a design prompt", "hand this to a design session", "are the requirements ready", "is the design ready to build", "review the requirements", "review the design", "review the build", "build the spec", "build this design", "write a prompt for the fresh agent", "prompt for a clean session", "hand this spec to an agent", "draft a PR description", "write a PR description", "generate a PR description", "draft PR text", "PR overview".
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
- File names - this skill names a spec's files without their number prefix, and its stage folders as they sit in a spec holding all three, as `2-design/decisions.md`. On disk each carries the number its place in the stage gives it, such as `2-design/5-decisions.md`, or `1-design/5-decisions.md` in a sub-spec with no requirements stage.
- Decisions file - `decisions.md` in the requirements and design stage folders: every open decision and every assumption that stage raised.
- Review notes - `review.md` in each stage folder: what that stage's review found and the outcome of each finding. The spec's `index.md` mirrors them as a status table, so which stages were reviewed shows without opening them.
- Acceptance criteria file - `1-requirements/acceptance-criteria.md`: the key checks a person runs by hand.
- Stage prompt - `prompt.md` in the design or build stage folder: the block that starts that stage in a fresh session.
- Tracker - whatever issue system the story lives in; this skill never names one. The read command comes from `issues.fetch_command`, the issue key from the user or the branch name.
- Stage - requirements, design or build. Each ends with its own review, Review Requirements, Review Design or Review Build, and on a complex feature with a handover to the next stage's session.
- Simple and small feature - two sizes on one scale, [references/feature-size.md](references/feature-size.md). A simple feature's stages run in a single session, all but its build review, pausing only for the user's decisions; a small feature's do too, and skip the design on the user's yes.
- Blocking - the marker on a decision the work cannot start without; [references/decisions-file-format.md](references/decisions-file-format.md) owns it.
- Gate - the command a build must pass before it is reviewed; Preflight says where a repo names it.
- Handoff to Review - the builder's handover section of `3-build/review.md`; [references/review-notes-format.md](references/review-notes-format.md) owns it.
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

### Write Requirements

Triggers: "draft requirements", "write requirements", "refine requirements", "tidy up the requirements", "fetch requirements", "spec this feature", an issue URL, or an issue key. Also "write a design prompt" and "hand this to a design session", which enter at step 8 and write the prompt whatever the feature's size.

Read [references/1-requirements/workflow.md](references/1-requirements/workflow.md) before the first step, and follow it.

### Write Design

Triggers: "draft design", "write the design", "design doc".

Read [references/2-design/workflow.md](references/2-design/workflow.md) before the first step, and follow it.

### Build

Triggers: a build prompt, "build the spec", "build this design", or a simple feature's design once its review says ready. Also a small feature's requirements, once their review says ready and the user has agreed to skip the design.

Read [references/3-build/build-workflow.md](references/3-build/build-workflow.md) before the first step, and follow it.

### Review Requirements

Triggers: the end of Write Requirements, "are the requirements ready", "review the requirements".

Checks the requirements against the story and [requirements-format.md](references/1-requirements/requirements-format.md), and the acceptance criteria against [their format](references/1-requirements/acceptance-criteria-format.md). It also checks that the scope leaves no reading open, no decision is blocking, and every file follows the text-generation skill. A subagent runs [the checklist](references/1-requirements/review-checklist.md); read [references/review-workflow.md](references/review-workflow.md) before the first step, and follow it.

### Review Design

Triggers: the end of Write Design, "is the design ready to build", "review the design".

Checks that a fresh session could build from the spec files alone: every new interface, construction site, test and build step named, no decision blocking, and every file following the text-generation skill. A subagent runs [the checklist](references/2-design/review-checklist.md); read [references/review-workflow.md](references/review-workflow.md) before the first step, and follow it.

### Review Build

Triggers: a build review prompt, "review the build".

Checks the code and tests against the user's `<code_guidelines>` and `<unit_test_guidelines>`, and the repo's `<repo_review_rules>` on top. It also checks that no quality-check ignore went in without a user decision, and that each quality-check fix resolves its finding rather than only quieting the check. `<build_reviewer>` runs these, as the default reviewer's Rules, Repo rules, Suppressions and Line moves checks, and writes its report per the code-review skill. It runs in a session of its own; read [references/review-workflow.md](references/review-workflow.md) before the first step, and follow it.

### Write Implementation Prompt

Triggers: "write a prompt for the fresh agent", "prompt for a clean session", "hand this spec to an agent", or handing over a complex feature's build. Where the spec has no design doc and its index does not mark the design skipped, the request is usually for the design prompt, which Write Requirements owns.

Write `3-build/prompt.md`, per [build-prompt-format.md](references/3-build/build-prompt-format.md), and `3-build/review-prompt.md` beside it, per [review-prompt-format.md](references/3-build/review-prompt-format.md). Re-check the spec's claims about code before naming which to verify. A claim you can confirm now is not worth the agent's time; one that rests on a signature or a construction site is.

### Write PR Description

Triggers: "draft a PR description", "write a PR description", "generate a PR description", "draft PR text", "PR overview".

Write `3-build/pr-description.md` (or the user's path) per [pr-description-format.md](references/3-build/pr-description-format.md).

## Rules

- Where a spec goes, how to find the one being worked on, what its folder is named, and how its files are laid out, numbered and split: [references/artifacts-directory.md](references/artifacts-directory.md) owns all of it. Read it before creating, moving or renumbering a spec file.
- Verify every prerequisite in the repo, never from a tracker, status column, or proposal doc. Done means merged with the consuming version published: check branch state and the pinned dependency version.
- Every artefact opens with YAML frontmatter carrying `created` and `updated` ISO dates (`YYYY-MM-DD`): both today on first write; later writes preserve `created` and advance `updated`.
- Decisions reach the user through the stage's `decisions.md`, never inline, each with its recommendation. Stop once per stage, naming the file and the decision numbers without restating them, and record each answer, from the chat or the file, in the file.
- [references/decisions-file-format.md](references/decisions-file-format.md) owns what an unanswered decision becomes. Two further stops are allowed: a small feature's suggestion to skip its design, which waits for a yes, and the findings a stage's review parks, each written as a blocking decision.
- Handing over a complex feature's stage: once its review says ready, write the next stage's prompt file, commit the spec folder alone, then start the next stage's session on that file, per the user's instructions for starting one. Say so in the stage's report rather than asking first.
- Title a handover's session with the stage it starts, a hyphen, then the spec's short name: `Design - searching by date`, `Build - searching by date`, and `Build Review - searching by date` for a build's review session.
- The handover is a session's last act: change nothing in the checkout after it.
- A build, simple or complex, hands over before its review rather than after it. Once its gate passes, it commits the spec folder alone and starts the review session on `3-build/review-prompt.md`.
- A sub-spec runs Write Design and Build as a spec of its own. The session that splits the spec writes each sub-spec's `index.md`.
- A method is named with its class wherever a spec file mentions it: ScopeFiles.isInScope, never a bare isInScope, in prose, tables, task lists, test-plan headings, diagram notes and code comments. A bare name sends a cold reader searching for its owner.

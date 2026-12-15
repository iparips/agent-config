---
created: 2026-12-15
updated: 2026-12-15
---

# Walkthrough

Two runs on paper. Reads are under skills/sdd/references/ unless they name SKILL.md; writes are in the spec folder, named without number prefixes.

## Simple Feature

One session through the build, then the review session.

| Step                   | Reads                                                                   | Writes                                           | Finding      |
|------------------------|-------------------------------------------------------------------------|--------------------------------------------------|--------------|
| Trigger and preflight  | SKILL.md, AGENTS.md Skill Inputs                                        | nothing                                          | F26          |
| Make the spec folder   | 1-requirements/workflow.md, artifacts-directory.md                      | three stage folders; index.md by inference       | F7           |
| Requirements           | requirements-format.md                                                  | 1-requirements/requirements.md                   | none         |
| Decisions, then stop   | decisions-file-format.md, SKILL.md Rules                                | 1-requirements/decisions.md                      | F1, F16      |
| Acceptance criteria    | acceptance-criteria-format.md                                           | 1-requirements/acceptance-criteria.md            | none         |
| Size the feature       | SKILL.md Glossary                                                       | one line in chat                                 | F24          |
| Requirements review    | SKILL.md Review A Stage, review-prompt.md; subagent reads the checklist | 1-requirements/review.md, index.md table         | F3, F4, F12  |
| Design                 | 2-design/workflow.md, design-format.md, unit-tests-format.md            | 2-design/design.md, 2-design/decisions.md        | F17          |
| Revisit the criteria   | acceptance-criteria-format.md                                           | 1-requirements/acceptance-criteria.md            | none         |
| Design review          | as the requirements review, with the design checklist                   | 2-design/review.md, index.md table               | F4           |
| Size again, start build| 3-build/review-prompt-format.md                                         | 3-build/review-prompt.md                         | F5           |
| Build                  | 3-build/build-workflow.md, the guidelines, the repo's review rules      | code, one commit per step                        | F2, F9, F13  |
| Build Notes, handover  | review-notes-format.md, SKILL.md Rules                                  | 3-build/review.md, a commit of the spec folder   | F15, F19     |
| Build review session   | 3-build/review-prompt.md, SKILL.md Review A Stage, the build reviewer   | 3-build/review.md, test-coverage.md, fixes       | F2, F10, F11 |

The run ends at the review session's report. Its fixes, its review notes and the index sit uncommitted, and no line says whose move is next: F2.

## Complex Feature

A handover after every stage. Steps the simple run already covers are left out.

| Step                   | Reads                                               | Writes                                                   | Finding |
|------------------------|-----------------------------------------------------|----------------------------------------------------------|---------|
| Requirements handover  | SKILL.md Rules, 2-design/prompt-format.md           | 2-design/prompt.md, a commit, a Design session           | F1, F6  |
| Design session starts  | 2-design/prompt.md, then SKILL.md and Write Design  | as the simple run                                        | F1      |
| Design review          | subagent reads the design checklist                 | 2-design/review.md; prompt marked spent by no step       | F4      |
| Design handover        | SKILL.md Write Implementation Prompt, both formats  | 3-build/prompt.md, 3-build/review-prompt.md, a commit    | F20     |
| Build session          | 3-build/prompt.md, 3-build/build-workflow.md        | code commits, Build Notes, a commit of the spec folder   | F2, F9  |
| Build review session   | 3-build/review-prompt.md, SKILL.md Review A Stage   | as the simple run                                        | F2, F11 |

No loop and no dead end: every handover names a prompt an earlier step wrote, and every review's findings land in that stage's `review.md`. The one prompt nothing writes is `1-requirements/prompt.md`, which neither run needs: F8.

## Checks That Passed

- Every relative link in SKILL.md and references/ resolves. The two `<url>` targets in pr-description-format.md are template text.
- Every plain-text "SKILL.md § X" pointer names a section that exists.
- File length: all within 120 lines but SKILL.md at 143, already known, and decisions-file-format.md at 125: F23.
- Skill Input names: code_guidelines and unit_test_guidelines match the AGENTS.global.md rows; work_dir and sdd.work_lifecycle_stages match this repo's AGENTS.md.
- The build_reviewer default uses the "skill § Workflow" form AGENTS.global.md defines, and code-review has a workflow of that exact name.
- The default build reviewer takes spec_folder, review_file with a heading, and author's notes, and writes test-coverage.md beside review_file, as Review A Stage and the artefact tree assume.
- The subagent the requirements and design reviews start is covered by the standing exception in AGENTS.global.md.
- issues.fetch_command has no row in either AGENTS file, so a fetch stops with the ask, as a required input should.
- The design's green `rect` is within what the mermaid skill allows for marking changed steps.
- The merge of the build review into Review A Stage is committed as a761062; skills/ had no uncommitted change when this was read.

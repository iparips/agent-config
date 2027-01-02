---
name: code-review
description: >
  Produce a PR-walkthrough review of a branch's changes as a structured folder of markdown:
  overview and verdict, a spec-compliance check as the first section, old-versus-new sequence
  diagrams, functional-equivalence check and pros and cons (both refactor-only), a single-file test
  outline with an affected-class diagram and gaps, open questions, and an interactive d3 collaborator
  call-graph (old code vs new). MUST load before reading any code when the user asks to "review a PR", "review this
  branch", "review this commit", "review this refactor", "walk me through this change", "create
  a review", or "is this behaviour-preserving".
  Also carries a lighter self-review workflow for the user's own branch: findings only, written
  into a review file beside a local spec, checked against that spec rather than the tracker. Load it when the
  user asks to "self-review", "review my own branch", "review my own changes", "review this before I
  push", "check my branch before I raise the PR", or "pre-push review".
---

# Code Review

Review a branch or commit. Two workflows, picked by whose branch it is: a walkthrough of someone else's, written as a folder of markdown, or a self-review of your own, checked against a local spec and written into a review file beside it.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- `<code_guidelines>` and `<unit_test_guidelines>` - Skill Inputs, below: the user's rules Self-Review checks every changed file against, each a skill name or a doc path.
- `<repo_review_rules>` - Skill Input, below: the repo's own review rules, checked on top of the user's.
- text-generation - every file either workflow writes.
- mermaid - every diagram.

## Preflight: Resolve Skill Inputs

Resolve each input per the Skill Inputs section of the user-level AGENTS.md, which owns the lookup, the defaults and the ask for a required input. Never hardcode a value.

| Variable             | Holds                                        | Read by                                             | Required | Default                                                                       |
|----------------------|----------------------------------------------|-----------------------------------------------------|----------|-------------------------------------------------------------------------------|
| issues.fetch_command | the command that reads the issue             | Produce a Review                                    | yes      | -                                                                             |
| code_guidelines      | the skill or doc holding the code rules      | Self-Review, a rule check asked of Produce a Review | no       | none: the Rules check skips production code, flagged per the note below       |
| unit_test_guidelines | the skill or doc holding the unit-test rules | Self-Review, a rule check asked of Produce a Review | no       | none: the Rules check skips tests, flagged per the note below                 |
| repo_review_rules    | the doc holding the repo's own review rules  | Self-Review                                         | no       | no repo rules: the Repo rules and Suppressions checks are not applicable      |

Where either guideline input is unset, say so to the user once, before the first check, and say that the review would catch rule breaches in that half of the code if one were supplied. Record the Rules check's skipped half in the checks table rather than marking it a pass.

`repo_review_rules` names the doc holding the repo's review rules, as a path from the repo root with an optional `§ Heading`. It is separate from the two guideline inputs, which hold the user's rules, and applies on top of them. It says what counts as a suppression and who approves one, and holds any review rule of the repo's own, such as a report that must come back clean.

Self-Review also reads one repo declaration, said once when absent and never a stop:

- `## Review Tooling` - a heading in the repo's AGENTS.md listing its tooling, one bullet each: Gate, the command a build must pass before it is reviewed, and Health report, where the repo has one. Absent: the Gate check is not applicable.

## Glossary

- Walkthrough - the narrative review artefact: what changed, old vs new path, equivalence, trade-offs, coverage, open questions.
- report_dir - the folder the walkthrough files are written to. Mandatory for Produce a Review, unused by Self-Review.
- spec_folder - the folder holding the requirements the branch was built from, and its design doc where one was written. Mandatory for Self-Review; the caller passes it.
- review_file - the file Self-Review writes into, with an optional h2 heading to write under. Optional: by default `self-review.md` in spec_folder, under a Self-Review heading.
- Handoff to review - a section the author left in review_file before the review, where there is one: the base commit the change started from, the gate that passed, each departure from the spec with its reason, and each gate or rule finding the author cleared, with its fix.

## Workflows

### Produce a Review

Triggers: "review a PR", "review this branch", "review this commit", "review this refactor", "walk me through this change", "is this behaviour-preserving".

1. Read [report-template.md](references/report-template.md) first. It defines the folder shape and what evidence each section needs. Plan the review around it.
2. Assess fit before gathering evidence. If the change shape does not match the template (e.g. a greenfield feature with no old path to diff), flag the misfit to the user in one line with a proposed adjustment, then await direction. Minor awkwardness is not a misfit.
3. Decide whether the change is a refactor (behaviour-preserving restructure). The template's folder shape says which sections that drops.
4. Load text-generation before writing any file, and mermaid before drawing any diagram.
5. Gather evidence: the commit diff, the old and new call paths, the changed test files, and the issue/story for spec compliance.
6. Check the comments, per the Comments rule below. A false one goes in the open questions file.
7. Generate the d3 collaborator call-graph as `<report_dir>/diagrams/call-graph.html`, following [call-graph-template.md](references/call-graph-template.md).
8. Write the files per the template.

### Self-Review My Own Branch

Triggers: "self-review", "review my own branch", "review my own changes", "review this before I push", "check my branch before I raise the PR", "pre-push review".

1. Read [self-review-template.md](references/self-review-template.md) first. It defines the file shape and the checks to run.
2. Take spec_folder and review_file from the caller. Where spec_folder is missing, stop and ask for it.
3. Resolve the change: from the base commit the handoff to review names to the working tree, or the branch's diff against its merge base where there is none.
4. Load `<code_guidelines>` and `<unit_test_guidelines>`, with any language reference each names for the repo, and the doc `<repo_review_rules>` names, before reading the code.
5. Treat the requirements and design docs in spec_folder as the spec, or the requirements alone where it holds no design doc. Read them, then the handoff to review, before the code. A departure the handoff records with its reason is not a finding unless the reason fails.
6. Load text-generation before writing any file, and mermaid before the coverage flowchart.
7. Run every check in the template and record each result, passes included.
8. Write the test-coverage artefact beside review_file, to the same `3-tests.md` spec the walkthrough uses. Coverage is the one section a self-review keeps in full, because the spec cannot tell you what the tests actually reach.

## Rules

- In Produce a Review, report_dir is mandatory. Stop and ask if it has not been provided. Self-Review ignores it and writes to review_file instead.
- Trace the old path from the parent commit's source and the new one from HEAD, reading method bodies rather than the diff alone. Every diagram and the call graph show every collaborator on the path, not only the ones the change touched.
- Comments: check that every comment in a changed file, and every one elsewhere that describes changed code, is true of the code as it stands. Read the code it describes, not the comment alone. Cover doc comments, externals headers, whose list is traced through every class downstream, and package diagrams, whose classes and arrows are checked against the imports and calls. A comment the change made false is a finding even where its own line did not change.
- Produce a Review fetches the issue with `issues.fetch_command` for spec compliance. Self-Review never fetches it, because spec_folder holds the spec.
- Produce a Review is a walkthrough and does not produce line-level rule violations; load the guidelines there only for a rule-by-rule check the user asks for. Self-Review is the opposite: findings only, no narrative, every changed file checked against both guidelines.

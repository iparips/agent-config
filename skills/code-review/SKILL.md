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
  into the change folder's review notes, checked against the local design doc rather than the tracker. Load it when the
  user asks to "self-review", "review my own branch", "review my own changes", "review this before I
  push", "check my branch before I raise the PR", or "pre-push review".
---

# Code Review

Review a branch or commit. Two workflows, picked by whose branch it is: a walkthrough of someone else's, written as a folder of markdown, or a self-review of your own, written into the change folder's review notes.

## Preflight: Resolve Skill Inputs

Read the `## Skill Inputs` tables and take `work_dir`, following the `sdd` skill's Preflight: Resolve Skill Inputs rather than a copy of it here. Produce a Review's spec-compliance step also reads the issue with `issues.fetch_command`; stop and ask there if that row is missing. Never hardcode either value.

Self-Review also reads two repo declarations, said once when absent and never a stop:

- `code-review.review_rules` - a Skill Inputs row naming the doc that holds the repo's review rules, as a path from the repo root with an optional `§ Heading`: what counts as a suppression, who approves one, and any review rule of the repo's own. Absent: no repo rules, and the Suppressions check is not applicable.
- `## Review Tooling` - a heading in the repo's AGENTS.md listing its tooling, one bullet each: Gate, the command a build must pass before it is reviewed, and Health report, where the repo has one. Absent: the Gate check is not applicable.

## Glossary

- Walkthrough - the narrative review artefact: what changed, old vs new path, equivalence, trade-offs, coverage, open questions.
- report_dir - the folder the walkthrough files are written to. Mandatory for Produce a Review, unused by Self-Review.
- Change folder - the story folder holding the requirements, design, and tasks docs for your own in-flight work. Self-Review writes into it.
- Build Notes - the builder's section in the sdd review notes: the base commit, the gate that passed, and each departure from the design.

## Workflows

### Produce a Review

Triggers: "review a PR", "review this branch", "review this commit", "review this refactor", "walk me through this change", "is this behaviour-preserving".

1. Read [report-template.md](references/report-template.md) first. It defines the folder shape and what evidence each section needs. Plan the review around it.
2. Assess fit before gathering evidence. If the change shape does not match the template (e.g. a greenfield feature with no old path to diff), flag the misfit to the user in one line with a proposed adjustment, then await direction. Minor awkwardness is not a misfit.
3. Decide whether the change is a refactor (behaviour-preserving restructure). The template's folder shape says which sections that drops.
4. Load text-generation before writing any file, and mermaid before drawing any diagram.
5. Gather evidence: the commit diff, the old and new call paths, the changed test files, and the issue/story for spec compliance.
6. Generate the d3 collaborator call-graph as `<report_dir>/diagrams/call-graph.html`, following [call-graph-template.md](references/call-graph-template.md).
7. Write the files per the template.

### Self-Review My Own Branch

Triggers: "self-review", "review my own branch", "review my own changes", "review this before I push", "check my branch before I raise the PR", "pre-push review".

1. Read [self-review-template.md](references/self-review-template.md) first. It defines the file shape and the checks to run.
2. Resolve the change folder: the spec folder for this branch's work, under the spec root the `sdd` skill resolves. Write the findings into its review notes, in the Build Review section the sdd skill's review notes format defines, rather than a file of their own. Never create a Reviews category for your own branch.
3. Resolve the change: from the base commit the Build Notes name to the working tree, or the branch's diff against its merge base where there are none.
4. Load the code-generation and code-unit-tests skills, with the language reference each names for the repo, before reading the code.
5. Treat the requirements and design docs in that folder as the spec. Read them, then the Build Notes, before the code.
6. Load text-generation before writing any file, and mermaid before the coverage flowchart.
7. Run every check in the template and record each result, passes included.
8. Write the test-coverage artefact beside the review notes, to the same `3-tests.md` spec the walkthrough uses. Coverage is the one section a self-review keeps in full, because the design doc cannot tell you what the tests actually reach.

## Rules

- In Produce a Review, report_dir is mandatory. Stop and ask if it has not been provided. Self-Review ignores it and writes to the change folder instead.
- Trace the old path from the parent commit's source and the new one from HEAD, reading method bodies rather than the diff alone. Every diagram and the call graph show every collaborator on the path, not only the ones the change touched.
- Produce a Review fetches the issue with `issues.fetch_command` for spec compliance. Self-Review never fetches it, because the local design doc is the spec.
- Produce a Review is a walkthrough and does not produce line-level rule violations; load code-generation and code-unit-tests there only for a rule-by-rule check the user asks for. Self-Review is the opposite: findings only, no narrative, every changed file checked against both.

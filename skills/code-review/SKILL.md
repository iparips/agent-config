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
  Also carries a lighter self-review workflow for the user's own branch: one findings-only file written
  into the change folder, checked against the local design doc rather than the tracker. Load it when the
  user asks to "self-review", "review my own branch", "review my own changes", "review this before I
  push", "check my branch before I raise the PR", or "pre-push review".
---

# Code Review

Review a branch or commit. Two workflows, picked by whose branch it is: a walkthrough of someone else's, written as a folder of markdown, or a self-review of your own, written as one findings file in the change folder.

## Preflight: Resolve work_dir

Read the `## Skill Inputs` tables and take `work_dir`, following the `sdd` skill's
Preflight: Resolve Skill Inputs rather than a copy of it here. Produce a Review's
spec-compliance step also reads the issue with `issues.fetch_command`; stop and
ask there if that row is missing. Never hardcode either value.

## Glossary

- Walkthrough - the narrative review artefact: what changed, old vs new path, equivalence, trade-offs, coverage, open questions.
- report_dir - the folder the walkthrough files are written to. Mandatory for Produce a Review, unused by Self-Review.
- Change folder - the story folder holding the requirements, design, and tasks docs for your own in-flight work. Self-Review writes into it.

## Workflows

### Produce a Review

Triggers: "review a PR", "review this branch", "review this commit", "review this refactor", "walk me through this change", "is this behaviour-preserving".

1. Read [report-template.md](references/report-template.md) first. It defines the folder shape and what evidence each section needs. Plan the review around it.
2. Assess fit before gathering evidence. If the change shape does not match the template (e.g. a greenfield feature with no old path to diff), flag the misfit to the user in one line with a proposed adjustment, then await direction. Minor awkwardness is not a misfit.
3. Decide whether the change is a refactor (behaviour-preserving restructure) or not. This decision drives which sections you write: functional-equivalence and pros-and-cons are refactor-only. Omit them for a feature, bug fix, or behaviour change, and renumber the remaining top-level files so there are no gaps.
4. Load text-generation before writing any file. Load mermaid before drawing any diagram (the class and sequence diagrams in the diagrams folder, and the affected-class diagram in 3-tests.md). Both are pre-write rulebooks.
5. Gather evidence: the commit diff, the old and new call paths, the changed test files, and the issue/story for spec compliance. Trace the old path from the parent commit, not from memory.
6. Generate the d3 collaborator call-graph as `<report_dir>/diagrams/call-graph.html`, following [call-graph-template.md](references/call-graph-template.md). One file, new graph on top expanded, old graph below collapsed, each in its own collapsible section. Populate the new graph from HEAD and the old graph from the parent commit.
7. Write the files per the template. Spec compliance is file 2 and tests is file 3, a single flat file. The diagrams folder is unnumbered; files inside it keep number prefixes. Skip the refactor-only sections when step 3 said this is not a refactor, and renumber so there are no gaps.

### Self-Review My Own Branch

Triggers: "self-review", "review my own branch", "review my own changes", "review this before I push", "check my branch before I raise the PR", "pre-push review".

1. Read [self-review-template.md](references/self-review-template.md) first. It defines the file shape and the checks to run.
2. Resolve the change folder: the spec folder for this branch's work, under the spec root the `sdd` skill resolves. Write one file there, taking the next free numeric prefix. Never create a Reviews category for your own branch.
3. Treat the requirements and design docs in that folder as the spec. Read them before the code.
4. Load text-generation before writing any file, and mermaid before the coverage flowchart.
5. Run every check in the template and record each result, passes included.
6. Write the test-coverage artefact beside the findings file, to the same `3-tests.md` spec the walkthrough uses. Coverage is the one section a self-review keeps in full, because the design doc cannot tell you what the tests actually reach.

## Rules

- In Produce a Review, report_dir is mandatory. Stop and ask if it has not been provided. Self-Review ignores it and writes to the change folder instead.
- The old path must be traced from the parent commit's actual source, not reconstructed from the diff alone.
- In Produce a Review, spec compliance is its own section (file 2, first after the index) and is mandatory: fetch the issue, list acceptance criteria, state pass or fail. If the issue cannot be fetched, say so and mark spec compliance unverified rather than skipping it. Self-Review has no such section, because the local design doc is the spec.
- Fetch the issue with `issues.fetch_command`. Self-Review does not fetch the issue at all.
- Produce a Review is a walkthrough and does not produce line-level rule violations. Self-Review is the opposite: findings only, no narrative. For a rule-by-rule check in either, load the code-generation and code-unit-tests skills.

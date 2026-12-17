---
name: repo-docs
description: >
  The documentation layout a repo should have: one entry file per audience (README.md for users, CONTRIBUTING.md for contributors, AGENTS.md for agents), and a docs/ tree of numbered, indexed pages under user, developer, release-notes and spec. Use to review a repo's docs against that layout, or to reshape a repo's docs to match it. Triggers: "review the docs structure", "review this repo's docs layout", "check the docs against the layout", "shape the docs", "restructure the docs", "set up the docs for this repo", "lay out the docs like tyto".
---

# Repo Docs

The layout every repo's documentation follows, taken from obsidian-tyto (https://github.com/iparips/obsidian-tyto), the worked example. [references/docs-layout-format.md](references/docs-layout-format.md) owns the shape: which files exist, where each lives, what each holds and how they link.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- text-generation - numbering, index files, the 120-line limit and the splitting convention every docs folder follows, and the prose of every page.
- sdd - owns docs/spec: its stages, its folder names and everything inside it.
- adr - owns the ADRs folder and every record in it.
- mermaid - the diagrams in architecture pages.

## Glossary

- Entry file - the one root file an audience starts from: README.md, CONTRIBUTING.md or AGENTS.md.
- Index - a folder's `1-index.md`, or architecture's `1-overview.md`: a title, a one-line purpose, and one bullet per page.
- Optional section - a docs folder that exists only where the repo does that activity: evals, manual-testing, release-notes, ADRs.

## Workflows

### Review Docs Against The Layout

Triggers: "review the docs structure", "review this repo's docs layout", "check the docs against the layout".

Read [references/docs-workflow.md](references/docs-workflow.md) § Review before the first step, and follow it.

### Shape Docs To The Layout

Triggers: "shape the docs", "restructure the docs", "set up the docs for this repo", "lay out the docs like tyto".

Read [references/docs-workflow.md](references/docs-workflow.md) § Shape before the first step, and follow it.

## Rules

- Never reshape anything inside docs/spec or the ADRs folder. Check only that each exists where the repo's AGENTS.md Skill Inputs row says, and that the entry files link to it. A repo with specs elsewhere and no work_dir row is a finding, fixed through the sdd skill.
- Never create an optional section the repo has no content for. A missing optional section is not a finding.
- Content beats layout. Where a page's content does not fit any slot in the format, flag the misfit once as a one-line proposal rather than forcing it into the nearest folder.
- A move or split rewrites inbound links, so the user agrees the plan before any file moves.

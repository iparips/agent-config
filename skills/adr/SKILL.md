---
name: adr
description: >
  Architecture Decision Records: a record of one decision, its problem, the criteria the options are judged by, the options and the preferred one. MUST load before writing or drafting an ADR in any repo. Triggers: "write an ADR", "record this decision", "decision record", "draft an ADR".
---

# Architecture Decision Records

An ADR records one architectural decision so a reader who knows none of its history can follow why it was made. [references/adr-format.md](references/adr-format.md) owns where a record lives, its name, its heading and its sections.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- text-generation - the prose, and the 120-line file limit a record stays within.
- mermaid - every diagram, rendering with mmdc included.

## Glossary

- Record - one ADR file in `<adr_dir>`.
- Selection criteria - the numbered list every option is judged against, and the preferred option is chosen by.
- Follow-up - work the decision defers, written at the end of the preferred option with the evidence that would trigger it.

## Preflight: Resolve Skill Inputs

The value comes from the `## Skill Inputs` table in the AGENTS.md of the repo being worked in. The Skill Inputs section of the user-level AGENTS.md owns how that lookup works and the ask when the row is missing.

| Variable | Holds                                        | Read by      | Required | Default |
|----------|----------------------------------------------|--------------|----------|---------|
| adr_dir  | the folder this repo keeps its ADRs in       | Write An ADR | yes      | -       |

`<adr_dir>` is relative to the root of the repo being worked in. It differs per repo, so it never has a user-level row.

## Workflows

### Write An ADR

Triggers: "write an ADR", "record this decision", "decision record", "draft an ADR".

Read [references/adr-workflow.md](references/adr-workflow.md) before the first step, and follow it.

## Rules

- A record follows the format file's sections in its order. Where the decision does not fit them, say so once, as a one-line proposal, and wait for direction.

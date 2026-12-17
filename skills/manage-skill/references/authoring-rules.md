# Authoring Rules

What a skill's content may and may not hold. Read before writing, updating or auditing a skill.

## Portability And Single Ownership

- No absolute paths in a skill. Test: would this value differ on another machine, or for another user? Then it is a Skill Input, not a literal. Name the variable in the skill (`<work_dir>`), add the row to the `## Skill Inputs` table in the user-level AGENTS.md, or in the machine's local inputs file where the value is private, as that file's Skill Inputs section says, and give the skill a `## Preflight: Resolve <var>` block: a table of its inputs, each marked required or given its default, pointing at the user-level AGENTS.md's Skill Inputs section for the lookup and the ask. Copy the shape from sdd.
- No harness-specific tool names. One copy of each skill is symlinked into Claude Code, Rovo, and Codex, so a tool name that is valid in one is silently wrong in the others. Write the operation, not the tool: "re-read the changed lines", not "call expand_code_chunks". Same for harness APIs - describe loading a skill, do not write `get_skill(...)`. MCP tool names are fine, they are the same wherever the server is connected.
- One owner per rule, everyone else points at it. Restating a borrowed rule guarantees the copies drift apart, and the reader cannot tell which one won. Current owners: mermaid owns all diagram syntax and styling; text-generation owns prose, formatting, and file length; code-generation owns editing discipline; each skill's own format or template file owns its artefact shape. Name the owner and move on: "the mermaid skill owns every syntax and styling rule; do not restate it here."
- No snapshot data. Import counts, dependency-version tables, "as of" surveys: nobody re-runs them, so they rot into confident wrong answers. Keep the rule the survey produced, drop the numbers.
- No reimplementing a script the skill ships. If the skill carries `scripts/foo.py`, document how to invoke it and which failure modes it exists to prevent. The script is the spec for its own algorithm; a prose copy of it only tells you what the code used to do.
- State each fact once per skill. A step that repeats in every workflow is a Rule, not a step. A reference file that re-opens with the same preamble as its siblings should point at the Rule instead.
- No notes-to-self. A TODO about where a file really belongs, or a line explaining what a past edit changed, is not an instruction to the agent. Take it to a ticket and delete it from the skill.

## Encode The Look, Not The How

- A skill's main job is to encode how its artefact looks: layout, numbering, headings, diagram style, table shape, naming, and where files land. These are preferences no model infers.
- For a skill that produces an artefact, put the shape in a format or template file and keep SKILL.md a thin shell: read that file first, plan the evidence around its sections.
- Before gathering evidence, check the format fits the request. Flag only a genuine shape misfit, once, as a one-line proposal, and await direction.
- SKILL.md keeps only the non-obvious: cross-skill composition, output paths, scope constraints, and the misfit rule. A workflow that reads "open files, search, write report" restates defaults.

## Capture User Preferences, Not General Knowledge

- Keep a line only if an Opus-class agent would act differently without it. A paraphrase of the title, or the obvious next step (read before editing, separate concerns), is cut.
- Keep a rule the user holds because they were bitten by its absence, even when it looks general.
- A rules skill's Glossary defines only terms the user coined, such as "tidy-up".
- A rules skill's workflow steps are deltas on a composed skill ("X must be byte-for-byte identical"), not the full procedure.
- Slim is the default. When in doubt, propose the slimmer version with a one-line summary of what survives and what goes.

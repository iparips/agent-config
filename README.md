# Agent Config

Version-controlled agent configuration: skills, global memory, and install
tooling for Claude Code, Rovo, and Codex. This tree is the single source of
truth; `install` symlinks its contents into each harness.

## Layout

- `skills/` - one directory per skill, each with a `SKILL.md` and optional
  `references/` or `scripts/` subfolder.
- `AGENTS.global.md` - global agent memory (personality, formatting rules).
  Linked into each harness's memory file.
- `AGENTS.local.md` - private, machine-specific Skill Inputs, such as paths into
  a notes vault. Git-ignored; `install --memory` links it to
  `~/.agents/AGENTS.local.md` when it exists.
- `install` - symlinks skills, memory, harness config and scripts into
  `~/.claude`, `~/.rovo`, `~/.codex` and `~/.local/bin`.
- `scripts/` - executables a person runs, linked into `~/.local/bin`. Each one
  is self-documenting: its header block is what `--help` prints.
- `AGENTS.md` - repo conventions for an agent working here. `CLAUDE.md` links
  to it, since Claude Code reads that name.
- `spec` - one folder per change, sliced by state into `1-ideas`,
  `2-active` and `3-archived`. A spec folder is named for the date work started,
  in every stage, so moving one between stages never renames it.
- `backup` - stages, commits, and pushes any changed tracked files.

## Install

Run `./install` with no arguments to be prompted for what to install:
skills, memory, harness config, scripts, or all four.

```
./install --all                # everything, default targets
./install --skills             # skills only
./install --memory             # AGENTS.global.md, AGENTS.local.md + CLAUDE.md link
./install --harness            # hook scripts + settings merge
./install --scripts            # scripts/ -> ~/.local/bin
./install --dry-run --all      # preview changes
```

Re-running is safe. Every stage is idempotent, and the skills stage prunes
links whose source skill was removed. Collisions with real files prompt for
overwrite (backed up first), skip, or stop; `--force` overwrites all.

See `./install --help` for environment overrides and full behaviour.

## Backup

`./backup` commits and pushes all tracked changes with message "Backup". A
no-op when nothing changed.

## Skills

| Skill            | Purpose                                                                                        |
| ---------------- | ---------------------------------------------------------------------------------------------- |
| adr              | Architecture Decision Records: problem, selection criteria, options and the preferred one.     |
| code-generation  | Rules for writing or editing production/test code: size limits, structure, editing discipline. |
| code-review      | PR-walkthrough review of a branch, plus a lighter self-review workflow.                        |
| code-unit-tests  | JUnit test conventions: branch coverage, structure, mocking, AssertJ assertions.               |
| context-audit    | Meters what a session pulled into context and reports token budget and impact.                 |
| investigate-code | Focused code investigation: call chains, data flow, ownership, findings report.                |
| manage-skill     | Creates, updates, or publishes authored skills; audits the skills tree for drift.              |
| mermaid          | Mermaid diagram conventions for local and wiki rendering.                                      |
| sdd              | Spec Driven Development: ideas, requirements, design, build, reviews and PR description.       |
| text-generation  | Markdown writing rules: sentence/paragraph length, structure, formatting.                      |

Each skill's `SKILL.md` states when it must load, so check there for full
trigger conditions.

Only cross-repo skills live here. A skill tied to one repo lives in that repo,
under `.agents/skills/`, and resolves its variables from that repo's own memory
file.
# Working On This Repo With An Agent

This tree is the version-controlled source of truth for agent configuration. Every harness reads it through symlinks the installer creates, so a change here is live in every harness at once, without a re-run for an edit in place.

Read [README.md](README.md) for the layout and the install commands. This file holds what an agent needs on top of that.

## What A Change Here Reaches

Editing a file in place needs no re-install: the harness dirs hold symlinks, so the change is already live. Adding, renaming or deleting a whole skill or script does need a re-run, because the link itself has to be made or pruned.

That cuts both ways. A skill edit is live in every harness the moment it is saved, including the session making the edit, so a rule reversed here contradicts every copy that restated it until those are fixed too.

## Skill Inputs

Values a skill resolves rather than hardcodes. A row here beats the same row in AGENTS.global.md, since this repo is the thing being described.

| Skill | Variable                  | Value                            |
| ----- | ------------------------- | -------------------------------- |
| sdd   | work_dir                  | spec                             |
| sdd   | sdd.work_lifecycle_stages | 1-upcoming, 2-active, 3-archived |

No categories row, so a spec folder sits directly under a stage. A folder is named for the date work started and keeps that name through every stage, so moving one is a move rather than a rename.

## The Installer

`install` is the shared engine: a work tree's own wrapper calls it with `NOTES_*` overrides, so both trees behave identically. Four components, each installable alone, each idempotent.

- Every stage reports `linked`, `unchanged/skipped` and `failed`. A run that says `failed: 0` did its job; a harness that is not installed reports as skipped, which is not a failure.
- A real file or foreign symlink in the way prompts for overwrite, skip or stop, and backs up what it replaces as `.pre-install-bak`. Put that choice to the user rather than reaching for `--force`.
- `--dry-run` prints the `ln` it would run. Use it before any change to the installer itself.
- `Operation not permitted` means the agent sandbox is blocking writes to a harness dir. Ask the user to run it from their own terminal rather than retrying.

Adding a component means five edits, and missing one fails quietly: the config variable, the `do_*` flag initialiser, the `install_*` function, the two arg-loop cases (`--all` and its own), and the dispatch block near the end. The no-component guard lists every flag too.

## Scripts

`scripts/` holds executables linked into `~/.local/bin`, which is already on PATH on this machine, so no shell startup file is edited. An executable there is self-documenting by convention: its header block is what `--help` prints, so the file is the only place the usage lives.

A script here is run from a shell, by a person or by an agent through Bash. `new-agent-tab` exists because a harness's subagent tool cannot make a top-level session: a subagent runs inside the caller and has no tab of its own. Driving iTerm2 does make one, and that is a shell job either way. A skill that could do its work without a shell belongs in `skills/` instead.

## Conventions

- This repo is public. Career, people and private-notes material never lands here, in a skill or anywhere else: it belongs in a repo-local skill of the private notes vault, whose own AGENTS.md names its skills directory. Check every new or edited skill for it before finishing.
- The skills are authored, not vendored. Third-party skills live in `~/.agents/skills/` so the installer does not manage links to code nobody here owns.
- No absolute paths, and no harness-specific tool names, in a skill. The `manage-skill` skill owns both rules and the reasoning; it is the skill to load before editing anything under `skills/`.
- One owner per rule. `mermaid` owns diagram syntax, `text-generation` owns prose and file length, `code-generation` owns editing discipline. A borrowed rule is a pointer, never a restatement.

---
created: 2026-09-17
updated: 2026-09-17
---

# Launching A Session Per Spec

## Motivation

A spec folder ends with a prompt file written to be handed to a fresh agent
session. Handing it over is manual: open a tab, change directory, copy the
fenced block out of the file without the preamble, paste it.

Ilya asked whether an agent could start those sessions instead. It can, but not
through the tool that looks like the answer: a harness spawns subagents, which
run inside the calling session and report back to it, never as a sibling
top-level session. A top-level session comes from the terminal, and an agent
reaches the terminal through a shell like anyone else.

## In Scope

### A prompt file cannot be handed over as it stands

A prompt file holds a human-facing preamble and then the pasteable block, fenced
as `text`. The preamble says what the file is for and which session it is meant
for, so sending the whole file sends instructions that were written about the
prompt rather than as part of it.

Pulling the block out by hand is the step that makes handing one over a chore,
and it is the step a script can do exactly.

### A top-level session is the one a subagent is not

A subagent is the wrong shape for this work. It has no tab, so it cannot be
watched, switched to, or left running while its parent does something else; its
permission prompts and task list belong to the parent.

The sessions Ilya wants are visible in the terminal and switchable. That is a
property of a terminal tab, so the tab is what has to be created.

### Nothing makes a repo script available as a command

An executable in a repo is run by its path. A command run often enough to be
worth a name needs a link into a directory on PATH, and the installer that
already links skills, memory and harness config links no scripts.

## Out Of Scope

- Running two sessions on one checkout at the same time. They share a working
  tree: both run the build, and each sees the other's half-finished code in the
  test suite. The script says so and launches one tab per call.
- Terminals other than iTerm2. The script prints the prompt instead, which is
  the manual path made one step shorter.

## References

### Task

- [scripts/new-agent-tab](../../../scripts/new-agent-tab) - the script, whose header block is its own documentation
- [install](../../../install) - the installer the scripts component was added to
- [AGENTS.md](../../../AGENTS.md) - repo conventions for an agent, written in the same change

### Project

- [skills/sdd/references/implementation-prompt-format.md](../../../skills/sdd/references/implementation-prompt-format.md) - the prompt file shape this reads, including the fenced block

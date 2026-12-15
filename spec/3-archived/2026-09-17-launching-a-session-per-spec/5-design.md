---
created: 2026-09-17
updated: 2026-09-17
---

# Design

## Goal

Turn a prompt file into a running top-level session in one command, and make
that command available the way the skills and memory already are.

## What The Script Does

```mermaid
flowchart LR
    File["A Prompt File [sdd spec folder]<br/>Responsibility: holds the pasteable block, fenced as text"]
    Script["new-agent-tab [agent-config scripts]<br/>Responsibility: extracts the block and opens a tab on it"]
    Term["iTerm2 [macOS]<br/>Responsibility: owns the tab, so the session is top-level"]
    Agent["A Fresh Agent Session<br/>Responsibility: builds the spec, with its own prompts and tasks"]

    Script --> File
    Script --> Term
    Term --> Agent
```

Arrows: uses-relationship (client to supplier).

Four steps, and the middle two are the reason the script exists rather than an
alias.

- The repo comes from the prompt file's own location, so the command works from
  any directory.
- The block is the first `text` fence. What sits outside it is written about the
  prompt, so sending it would send instructions meant for a reader.
- The block reaches the tab through a temporary file, not through the
  AppleScript string. A prompt holds quotes, backticks and newlines, and
  AppleScript escaping mangles all three. The tab removes the file once the
  agent has read it.
- The title defaults to the spec folder's name, so a row of tabs reads as a row
  of specs.

`--print` writes the block to stdout and opens nothing, which is both the
fallback for another terminal and the way to pipe it somewhere else.

## Where The Usage Lives

The header block, and nowhere else. `--help` prints it by reading the lines out
of the file, so a stale copy cannot exist. It covers usage, examples, the reason
a top-level session is not a subagent, the one-tab-at-a-time rule, and what to
do on another terminal.

## The Installer Component

A fourth component beside skills, memory and harness, following their shape
exactly: its own flag, a dry run, per-item reporting, and a prune inherited from
`link_one`.

It links every executable file in `scripts/` into `~/.local/bin`, creating that
directory when absent. A non-executable file is skipped and named, since a
script that was never `chmod +x` would otherwise link and fail to run.

The PATH check is a note rather than an edit. A startup file appended to by an
installer is a second place to maintain and is never pruned, so the run prints
the line and leaves the choice with the user.

Adding a component touches five places, and missing one fails quietly. They are
listed in [AGENTS.md](../../../AGENTS.md) so the next one is a checklist rather
than a rediscovery.

## Out Of Scope

- Parallel sessions on one checkout. Two agents share a working tree, so the
  script launches one tab per call and its header says why.
- Terminals other than iTerm2. Adding one means a branch in `open_tab`, which
  the header says.

## References

- [3-decisions.md](3-decisions.md) - D1 on how a session is created, D2 on the install, D3 on the usage
- [2-requirements.md](2-requirements.md) - the three things missing, with the files each starts in

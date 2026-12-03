---
created: 2026-09-17
updated: 2026-09-17
---

# Tasks

Built in one pass, recorded as three commits' worth of change. The script is
usable before the installer knows about it, and the docs are what stop the next
session rediscovering any of it.

## Commit 1: the script

- scripts/new-agent-tab extracts the first fenced text block and opens an iTerm
  tab on it, in the repo the prompt file lives in
- The block reaches the tab through a temporary file, since AppleScript escaping
  mangles quotes, backticks and newlines
- --print writes the block and opens nothing, which is the fallback for another
  terminal
- The header block is the usage, and --help prints it by reading the file

## Commit 2: the installer learns about scripts

- A fourth component, --scripts, linking each executable in scripts/ into
  ~/.local/bin and creating that directory when absent
- A non-executable file is skipped and named, so a script never chmod +x does
  not link and then fail to run
- The PATH check prints the export line rather than editing a startup file
- Five places to touch, per the design: the config variable, the flag
  initialiser, the function, both arg-loop cases, and the dispatch block

## Commit 3: the repo says what it is

- AGENTS.md holds what an agent needs beyond the README: the sdd inputs, what a
  change here reaches, the installer contract, and the five-place rule
- CLAUDE.md links to it, made by the memory component rather than by hand
- README.md counts four components and lists scripts/

Checks are in [4-acceptance-criteria.md](4-acceptance-criteria.md), and all four
need a terminal.

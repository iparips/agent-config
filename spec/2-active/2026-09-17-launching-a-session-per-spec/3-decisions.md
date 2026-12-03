---
created: 2026-09-17
updated: 2026-09-17
---

# Decisions

## Requirements

### Decisions

#### D1: How does a session get created? [resolved 2026-09-17]

By driving the terminal from a shell script. Ilya: a separate tab is enough.

| Option                  | Gives a watchable session | Cost                                     |
| ----------------------- | ------------------------- | ---------------------------------------- |
| A script driving iTerm2 | Yes                       | Chosen, and macOS with iTerm2 only       |
| A subagent              | No                        | No tab, and its prompts are the parent's |
| tmux windows            | Yes                       | A second keybinding layer over iTerm     |
| A different terminal    | Yes                       | Buys declarative layout nobody asked for |

A subagent was ruled out by what it is rather than by cost: it runs inside the
calling session, so it cannot be a tab.

tmux earns its place when sessions must survive a closed terminal or be
reattached from another machine. Neither applies to two specs in one checkout.

#### D2: How is the script made available as a command? [resolved 2026-09-17]

A fourth installer component, linking each executable in scripts/ into
~/.local/bin.

| Option                             | Cost                                         |
| ---------------------------------- | -------------------------------------------- |
| An installer component, symlinking | Chosen                                       |
| A line appended to the shell rc    | A second place to maintain, and never pruned |
| Run it by path                     | Nothing to install, and nothing to remember  |

~/.local/bin rather than /usr/local/bin: no sudo, and shells already put it on
PATH when it exists. On this machine it is already there, so no startup file is
edited at all; the component prints the export line only when the directory is
missing from PATH.

A symlink also inherits what the other components already have. It is pruned by
the same pass that prunes a removed skill, and an edit in place is live with no
re-run.

#### D3: Where does the usage live? [resolved 2026-09-17]

In the script's own header, printed by --help. Ilya asked for it to be
self-documenting so a fresh session knows how to use it.

The header is the only copy: --help reads it out of the file rather than
restating it, so the two cannot drift. What a reader needs beyond usage is the
reason the script exists, which is the part a fresh session would otherwise
reinvent as a subagent.

### Assumptions

- iTerm2 stays scriptable through AppleScript. It is how the tab is created, and
  a version that removed it would need another automation path. The failure is
  loud: the script says it could not drive iTerm2 and points at --print.

## Design

Written when the design is.

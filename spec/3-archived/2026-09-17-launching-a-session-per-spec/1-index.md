---
created: 2026-09-17
updated: 2026-09-17
---

# Launching A Session Per Spec: Spec

A spec folder ends with a prompt file written for a fresh agent session, and
handing it over was four manual steps: open a tab, change directory, pull the
fenced block out without its preamble, paste.

A harness cannot start those sessions through its subagent tool. A subagent runs
inside the caller and has no tab of its own, so it is never a sibling top-level
session. What a shell can do is drive the terminal, which is where one comes
from, and a person and an agent both have a shell.

- [2-requirements.md](2-requirements.md) - the preamble that cannot be sent, the session a subagent is not, and the command that does not exist
- [3-decisions.md](3-decisions.md) - how a session is created, how the command is installed, and where the usage lives
- [4-acceptance-criteria.md](4-acceptance-criteria.md) - four checks, all needing a terminal
- [5-design.md](5-design.md) - what the script does, and the fourth installer component
- [6-tasks.md](6-tasks.md) - three commits' worth, built in one pass

new-agent-tab takes a prompt file, extracts the first fenced text block, and
opens an iTerm tab running an agent on it in the repo the file lives in. The
usage is the script's own header, printed by --help, so there is one copy.

The installer gains a fourth component linking scripts/ into ~/.local/bin. No
shell startup file is edited: that directory is already on PATH here, and a line
appended by an installer is a second place to maintain that nothing prunes.

One tab at a time. Two sessions share a working tree, so each sees the other's
half-finished code in the test suite; the script's header says so.

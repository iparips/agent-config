---
created: 2026-09-17
updated: 2026-09-17
---

# Acceptance Criteria

The checks that need a terminal and a person reading a tab.

Two ran when this was built: the command resolves on PATH with no startup file
edited, and a second install relinks nothing. The first check ran once, by hand,
and is the one worth repeating whenever the prompt format moves. The last needs
a machine without iTerm2 and has not run.

### A prompt file becomes a running session

```gherkin
Given a spec folder holding a prompt file with a fenced text block
When  new-agent-tab is run on that file
Then  a new tab opens, named for the spec folder
And   it is in the repo the spec lives in
And   the agent starts on the block, without the file's preamble
```

The preamble clause is the one worth watching: it is written about the prompt,
so a session that received it would read it as instruction.

### The command is available after an install

```gherkin
Given a machine where the scripts component has not run
When  install --scripts runs
Then  new-agent-tab resolves on PATH
And   no shell startup file was edited
```

The second clause holds only where ~/.local/bin is already on PATH, which is the
normal case. Where it is not, the run says so and prints the line to add.

### A second run does nothing new

```gherkin
Given the scripts component has already run
When  it runs again
Then  it reports the link as unchanged rather than relinking
And   nothing else in ~/.local/bin is touched
```

### A terminal it cannot drive says so

```gherkin
Given a terminal that is not iTerm2
When  new-agent-tab is run on a prompt file
Then  it says it could not drive iTerm2
And   it names --print as the way to get the prompt
```

Runs without iTerm2 installed, which is the only way to check it by hand.

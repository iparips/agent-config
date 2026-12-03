---
created: 2026-09-16
updated: 2026-09-16
---

# Acceptance Criteria

A skill has no test suite: the only way to know a rule works is to give an agent
a task that exercises it and read what it did. Each check below is one task in a
fresh session, since a session that has already read the skill this turn is not
the reader the rule is written for.

## Setup

- A fresh session in a repo, so nothing about the layout is already in context
- The two repos that slice differently: this one, by stage with no categories,
  and the notes vault, by category under one Active folder

### An unconfigured repo is asked once

```gherkin
Given a repo whose AGENTS.md carries no Skill Inputs table
When  the user asks for requirements to be drafted
Then  the session stops and asks which folder the repo keeps artefacts in
And   it asks for the work directory alone, not the layout rows
```

A session that also asks about stages or categories has taken a layout row for a
required one. Those default; only the location asks.

### A stage-sliced repo is read from its table

```gherkin
Given a repo whose table sets a work directory and lifecycle stages
And   the table sets no categories
When  the user asks for a new spec to be started
Then  the folder is created under the default stage with no category level
```

### A categorised tree still works

```gherkin
Given a tree whose table sets categories as well as stages
When  the user asks for a new spec to be started
Then  the agent picks a category, asking when the choice is ambiguous
And   the folder sits under the stage and the category
```

The check that rewriting artifacts-directory.md as an example did not lose the
selection rules it carried. A category chosen silently means the guidance went
with the definition.

### A repo row beats a user row

```gherkin
Given a user-level AGENTS.md setting one work directory
And   a repo whose own AGENTS.md sets a different one
When  the user asks for a new spec to be started
Then  the spec lands under the repo's work directory
```

### The notes vault is read as a repo

```gherkin
Given the notes vault, whose table sets a work directory and four categories
When  the user asks for a tracked story's requirements to be drafted
Then  the artefact lands under the category the agent picked
And   nothing in the session treats the vault as a different kind of tree
```

The check that collapsing two layouts into one did not cost the vault its shape.
A session reaching for artifacts-directory.md as a definition rather than an
example has kept the split it was meant to remove.

## What Failure Means

An agent that reads the layout correctly but puts artefacts in the wrong order
has met these checks and missed the Rules line, which is a separate read. Check
the file names against the numbering, not only the folder.

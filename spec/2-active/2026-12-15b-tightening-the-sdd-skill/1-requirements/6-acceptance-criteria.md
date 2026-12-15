---
created: 2026-12-15
updated: 2026-12-15
---

# Acceptance Criteria

A skill has no test suite, so every check is a task given to a fresh session with the edited skill.

## Setup

- A scratch repo with a `work_dir` row in its AGENTS.md and a gate command under `## Review Tooling`
- A small feature to ask for, with one blocking and one non-blocking decision in it

### A skipped decision stays open until the user moves on

```gherkin
Given a requirements stage paused on one blocking and one non-blocking decision
When  the user answers the blocking one and keeps talking
Then  the non-blocking decision is still marked open
When  the user tells the session to go on
Then  it is marked resolved, taken by default, with today's date
```

### A request for a design prompt writes only the prompt

```gherkin
Given a simple feature's spec whose requirements are reviewed
When  the user says "write a design prompt" in a fresh session
Then  the session writes the design prompt and commits the spec folder
But   it rewrites no requirements file
```

### The design review stops reporting the four known gaps

```gherkin
Given a design written by a fresh session
When  its design review runs
Then  no finding names a missing test file, an unnamed construction site, missing replacement text for a stale doc, or an unmarked design prompt
```

A finding of one of these four means the sentence asking the author for it did not land.

### A build started in a later session still gets its review

```gherkin
Given a simple feature whose design was reviewed in an earlier session
And   no review prompt in its build folder
When  the user says "build the spec" in a fresh session
Then  the build ends by starting a review session
```

### The review session leaves a clean checkout

```gherkin
Given a build handed to its review session
When  the review fixes at least one finding and reports
Then  git status shows nothing to commit
And   the fix and the review notes are in commits the builder did not make
```

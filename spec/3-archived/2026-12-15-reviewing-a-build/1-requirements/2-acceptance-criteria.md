---
created: 2026-12-15
updated: 2026-12-15
---

# Acceptance Criteria: Reviewing A Build

## Setup

- A small spec in obsidian-tyto with a finished design and a build prompt written after this change ships
- obsidian-tyto's AGENTS.md carrying its review-rules declaration

### The build ends with a reviewer the builder did not run

```gherkin
Given a build session whose last commit passes verify
When  the session reaches its stage review
Then  the session starts a Review tab on 3-build/review-prompt.md and stops, having run no review of its own
And   the build's review notes record that tab's findings, each fixed, rejected or parked
```

### An unapproved suppression is a finding

```gherkin
Given a build that adds one eslint-disable comment no answered decision names
When  the reviewer runs
Then  the review notes carry a finding naming that comment's file and line
```

### A cosmetic split is a finding

```gherkin
Given a build that clears a long-function finding by splitting the body into two functions always called in sequence
When  the reviewer runs
Then  the review notes carry a finding naming the split
```

This one is a judgement: the reviewer has to see that the split leaves the code no easier to read.

### A repo with no declaration still gets a review

```gherkin
Given a repo whose AGENTS.md declares no review rules
When  a build in it reaches its stage review
Then  the reviewer says once that the repo declares none
And   the checks table marks the suppression row not applicable and records a result for every other row
```

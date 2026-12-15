---
created: 2026-12-15
updated: 2026-12-15
---

# Acceptance Criteria

Each check is a judgement of how a fresh session behaves, which no unit suite can reach.

## Setup

- This spec built and the skills installer run, so a new session loads the changed sdd skill
- A scratch branch of agent-config, so each run can be thrown away
- The small request used below: "add 'fix this diagram' as a trigger phrase to the mermaid skill's description", a one-line edit inside one skill

### A small feature gets a one-line skip suggestion

```gherkin
Given a fresh session and the small request
When  the user asks it to spec the change
Then  it writes the requirements and the acceptance criteria first
And   it suggests skipping the design in one line that names the reason
And   it waits for the user's answer before doing anything else
```

### Nothing is skipped without a yes

```gherkin
Given the session has suggested skipping the design
When  the user answers no
Then  it writes the design as it would for any feature
```

### The build's review still runs on a trimmed route

```gherkin
Given the user has said yes to skipping the design
When  the build finishes and its gate passes
Then  the session hands over to a build review session
And   it never suggests skipping that review
```

If the review reports the missing design as a finding, the self-review's Spec delta check, or step 5 of its workflow, still expects a design doc.

### A build that outgrows its size writes the skipped design

```gherkin
Given a build under way with the design skipped
When  the user asks for the same trigger in the code-review skill as well
Then  the builder stops, since the change now spans two skills
And   it writes the design before carrying on
```

### The index tells a skipped stage from one still owed

```gherkin
Given a spec whose design was skipped on the user's yes
When  the user opens its index.md
Then  the status table marks the design stage as skipped
And   a stage not yet started still reads as owed
```

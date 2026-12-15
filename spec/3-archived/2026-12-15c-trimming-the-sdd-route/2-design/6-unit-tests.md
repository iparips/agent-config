---
created: 2026-12-15
updated: 2026-12-15
---

# Paper Runs

The skills are prose, so each changed workflow is walked by hand against its edited text, in place of a unit suite. The input throughout is the acceptance criteria's small request: add "fix this diagram" as a trigger phrase to the mermaid skill's description. A leaf is what the edited text makes the session do; a run fails where no line of the text says it.

## Write Requirements (sdd)

Text: 1-requirements/workflow.md steps 6 and 8, SKILL.md Rules, feature-size.md.

```text
the small request
  step 6 reads it as small: one skill, no new file or input, no choice left
    one line names small and the reason, suggests skipping the design and its review
    waits; the Rules bullet allows this stop beside decisions and parked findings
  the line never offers the build's review for skipping
  user answers yes
    step 7 runs the requirements review
    step 8 marks Design skipped in index.md with the reason under Findings
    step 8 runs Build in this session
  user answers no
    step 8 goes on to Write Design, as for a simple feature
  the review's fixes leave a choice of how open
    step 8 routes on the size the fixes left: simple, so Write Design runs here
    the Design row is never marked skipped
a request touching two skills
  step 6 reads it as complex: two packages fail the Simple column
  makes no suggestion, and step 8 hands over to a design session
a doubtful size
  rounds up to simple, so no suggestion
```

## Build (sdd)

Text: SKILL.md Build spec and Build triggers, build-workflow.md, review-notes-format.md.

```text
design skipped on the user's yes
  the Build trigger matches a small feature's reviewed requirements
  step 2 takes the requirements' In Scope list as the order
    one bullet adds the trigger phrase: one commit
  step 6 writes Build Notes against the build spec
    following the requirements reads "No departures."
  step 7 hands over to the review session, which is never skipped
the user asks for the same trigger in code-review mid-build
  step 4: a second package, so the feature has outgrown small
    stops, says so, sets the Design row back to no
    runs Write Design; its build order starts after the commits made
a choice the requirements never made
  step 3 points at step 4, so it writes the design, not a decisions entry
design written
  steps 2, 3 and 6 read as they do today
```

## Review A Stage, for a build (sdd and code-review)

Text: review-workflow.md step 2, review-prompt-format.md, code-review SKILL.md and self-review-template.md.

```text
spec folder with no design doc
  Self-Review step 5 takes the requirements alone as the spec
  coverage is judged against the acceptance criteria
  the Spec delta row compares each asked-for change with the code
  a finding only the user can settle
    parked in the build spec's decisions file: 1-requirements/decisions.md
spec folder with a design doc
  every check reads as today; the row is named Spec delta
  a parked finding goes to 2-design/decisions.md
```

## Write Implementation Prompt (sdd)

Text: SKILL.md Write Implementation Prompt.

```text
"hand this spec to an agent" on a spec with the design skipped
  writes the build prompts, since the index marks the design skipped
the same request on a spec whose design is owed
  points to the design prompt, as today
```

---
created: 2026-12-03
updated: 2026-12-03
---

# Acceptance Criteria

## Setup

- A copy of each artefact produced before the change: one design doc, one code review folder, one mermaid sequence diagram and one investigation report
- The same prompts, saved so they can be rerun

### Artefacts look the same after slimming

```gherkin
Given the saved prompt that produced a design doc before the change
When  the user reruns it in a fresh session with the slimmed skills
Then  the new design doc has the same sections, numbering and file names
And   its tables and diagrams follow the same style
```

Repeat for the code review, the diagram and the investigation report. A difference in look means a cut removed a preference.

### Skills still load on their triggers

```gherkin
Given a fresh session
When  the user says "draft design", "review this branch" and "investigate how X works"
Then  sdd, code-review and investigate-code each load
```

### No employer residue remains

```gherkin
Given the slimmed skills
When  the user searches the repo for the previous employer's systems, the user's name and vault paths
Then  nothing is found outside this spec
```

### Each skill is shorter

```gherkin
Given the line counts in 2-requirements.md
When  the user counts each skill's lines after the change
Then  every skill is shorter, and the total is down by at least a third
```

If a skill barely shrinks, check whether its findings were applied before accepting it.

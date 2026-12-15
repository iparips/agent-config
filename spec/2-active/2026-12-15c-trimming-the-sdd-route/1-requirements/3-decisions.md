---
created: 2026-12-15
updated: 2026-12-15
---

# Decisions

## Decisions

### D2: Does the model suggest skipping before the acceptance criteria are written, or after the requirements review? [open, blocking]

Today the requirements stage writes the acceptance criteria (step 5 of its workflow), then sizes the feature (step 6), then runs its review (step 7). The skip suggestion goes at sizing, so by then the acceptance criteria already exist and there is nothing left to skip. The skill also allows one stop per stage for decisions, plus one for findings the review parks, and the suggestion's wait for a yes is a stop of its own.

Scenario: you ask for a "fix this diagram" trigger in the mermaid skill's description.

- Suggest after the review: the model writes requirements and acceptance criteria, the review reads both, then the model says "Skip the design: one line in one skill" and waits. You answer once, about a spec already checked.
- Suggest before the acceptance criteria: the model writes the requirements, says "Skip the design and the acceptance criteria: one line in one skill" and waits. Once you say yes, the review reads the requirements alone.

| Option                              | Cost                                                                          |
|-------------------------------------|-------------------------------------------------------------------------------|
| After the review                    | The acceptance criteria are always written, a few lines on a small feature    |
| Before the acceptance criteria      | The size is judged on requirements no reviewer has read, and may be wrong     |

Blocks the requirements-stage half of the design. The build changes do not depend on it.

Recommend after the review: a small feature's criteria cost a few lines, and the review is what catches a wrong size before you are asked to agree to it.

### D1: On a small feature, may the model suggest skipping the build's review too? [resolved 2026-12-15]

No, the build's review always runs. The user, taking the recommendation: a wrong "small" call costs most in code, and the review is the only step that would catch it.

Settled by the user: requirements are always written. After them, the model sizes the feature, and where a later stage or document would add nothing, it suggests skipping it, in one line with the reason, and waits for a yes. Going straight from requirements to build is the usual case.

The question was the last step. Today every build ends by starting a second session that reads the code cold and fixes what it finds.

Scenario: you ask for a "fix this diagram" trigger in the mermaid skill's description, a one-line edit. The model writes five lines of requirements and suggests skipping the design.

- Review always runs: the model makes the edit, commits it, and a review session opens, reads one line, and reports no findings.
- Review can be skipped: the model also suggests skipping the review, makes the edit, and reports the diff for you to read.

| Option                | Cost                                                         |
|-----------------------|--------------------------------------------------------------|
| Review always runs    | A second session for a change you can read in a minute       |
| Review can be skipped | A model that misjudges size ships code no fresh reader saw   |

The rest of the build does not depend on it.

## Assumptions

- The tightening spec is built first. If this one goes first, both rewrite Review A Stage and the stage workflows, and the second build merges by hand.

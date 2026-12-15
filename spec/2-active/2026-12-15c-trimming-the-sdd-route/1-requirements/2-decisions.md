---
created: 2026-12-15
updated: 2026-12-15
---

# Decisions

## Decisions

### D1: On a small feature, may the model suggest skipping the build's review too? [resolved 2026-12-15]

No, the build's review always runs. The user, taking the recommendation: a wrong "small" call costs most in code, and the review is the only step that would catch it.

Settled by the user: requirements are always written. After them, the model sizes the feature, and where a later stage or document would add nothing, it suggests skipping it, in one line with the reason, and waits for a yes. Going straight from requirements to build is the usual case.

The question was the last step. Today every build ends by starting a second session that reads the code cold and fixes what it finds.

Scenario: you ask for the missing "PR overview" trigger in the sdd skill's description, a one-line edit. The model writes five lines of requirements and suggests skipping the design.

- Review always runs: the model makes the edit, commits it, and a review session opens, reads one line, and reports no findings.
- Review can be skipped: the model also suggests skipping the review, makes the edit, and reports the diff for you to read.

| Option                | Cost                                                         |
|-----------------------|--------------------------------------------------------------|
| Review always runs    | A second session for a change you can read in a minute       |
| Review can be skipped | A model that misjudges size ships code no fresh reader saw   |

The rest of the build does not depend on it.

## Assumptions

- The tightening spec is built first. If this one goes first, both rewrite Review A Stage and the stage workflows, and the second build merges by hand.

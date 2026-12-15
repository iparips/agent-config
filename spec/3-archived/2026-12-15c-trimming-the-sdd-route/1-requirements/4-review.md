---
created: 2026-12-15
updated: 2026-12-15
---

# Review

## Requirements Review

2026-12-15. The reviewer said not ready. Ready: the user answered D2 the same day.

### Req-1: The criteria's small request is already done [fixed]

The setup asked for a "PR overview" trigger in the sdd skill's description, which skills/sdd/SKILL.md:15 has carried since the first commit. A fresh session would find nothing to change.

Fixed: the request is now a "fix this diagram" trigger in the mermaid skill's description, absent today. D1's scenario uses it too.

### Req-2: The acceptance criteria are written before the suggestion that would skip them [parked]

In Scope lets the model suggest skipping the acceptance criteria at sizing, but skills/sdd/references/1-requirements/workflow.md step 5 writes them before step 6 sizes the feature.

Parked: D2, answered: the acceptance criteria are always written, so only the design is offered for skipping.

### Req-3: References under-name what assumes a design [fixed]

They cited only the Design delta row. skills/code-review/SKILL.md lines 78 and 87, self-review-template.md lines 3, 43 and 62, and build-workflow.md's opening and step 3 also treat the design doc as present.

Fixed: References name each, and In Scope says the build review takes the requirements as its spec where no design was written.

### Req-4: The wait for a yes is a stop the stop rule does not allow [parked]

SKILL.md Rules allow one decisions stop per stage plus one for parked findings. In Scope adds a wait without saying where it sits against the requirements review.

Parked: D2, answered: the stop comes at sizing, before the review, and In Scope names the stop rule's change.

### Req-5: Criterion 4 assumes a skill counts as a package [fixed]

The size test is stated in packages, and nothing says what a package is in agent-config.

Fixed: In Scope's size bullet says a skill is one package in this repo.

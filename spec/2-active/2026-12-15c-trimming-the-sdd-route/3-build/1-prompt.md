---
created: 2026-12-15
updated: 2026-12-15
---

# Build Prompt

Starts the build session for trimming the sdd route. Pass this file to `new-agent-tab`, or paste the block into a fresh session.

```text
Build the spec in spec/2-active/2026-12-15c-trimming-the-sdd-route: a small feature's design can be skipped on the user's yes, and a design-less build works from the requirements.

Read up front:
1. index.md
2. 1-requirements/1-requirements.md and 1-requirements/3-decisions.md
3. 2-design/2-design.md - its Build Order is the commit sequence
4. 2-design/7-decisions.md - why the build spec, feature-size.md and the parked-findings file

Read immediately before the commit that needs it:
- step 1: 2-design/5-code-review-text.md
- step 2: 2-design/3-sdd-build-text.md
- step 3: 2-design/4-sdd-routing-text.md
- step 4: 2-design/6-unit-tests.md

Repo conventions: AGENTS.md and README.md. Load the manage-skill skill before editing anything under skills/.

Verify before trusting:
- The design's line numbers were read at f7382cc. Check each against the quoted text before replacing it; the quote wins.
- skills/sdd/SKILL.md is 119 lines, so the Build spec glossary line takes it to exactly 120 and nothing else may grow it.
- This repo declares no gate. The gate is the hand-run check under each Build Order step.

End to end: 1-requirements/2-acceptance-criteria.md needs a fresh session on the installed skill, so it is left for the user.

Load the sdd skill and run its Build workflow.
```

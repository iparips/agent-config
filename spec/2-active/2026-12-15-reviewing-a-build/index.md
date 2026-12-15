---
created: 2026-12-15
updated: 2026-12-15
---

# Reviewing A Build

The build's stage review moves to a fresh reviewer that delegates to the code-review skill, checks the code rules and suppressions, and reads the repo's own review rules.

## Files

- [1-requirements/1-requirements.md](1-requirements/1-requirements.md) - why the build review changes and what is in scope
- [1-requirements/2-acceptance-criteria.md](1-requirements/2-acceptance-criteria.md) - the checks run by hand on a real build
- [1-requirements/3-decisions.md](1-requirements/3-decisions.md) - D1 to D5 and the assumptions
- [1-requirements/4-review.md](1-requirements/4-review.md) - the requirements review's findings and outcomes
- [2-design/1-prompt.md](2-design/1-prompt.md) - the prompt that started the design session; spent
- [2-design/2-design.md](2-design/2-design.md) - goal, behaviour change, how the review session starts, build order with its hand-run checks
- [2-design/3-review-prompt-format.md](2-design/3-review-prompt-format.md) - the new format file for the build's review prompt, as pasted
- [2-design/4-sdd-text.md](2-design/4-sdd-text.md) - every edit to the sdd skill and its references
- [2-design/5-code-review-text.md](2-design/5-code-review-text.md) - every edit to the code-review skill and its self-review template
- [2-design/6-obsidian-tyto-text.md](2-design/6-obsidian-tyto-text.md) - the second repo's Skill Inputs row, tooling heading and stale line
- [2-design/7-decisions.md](2-design/7-decisions.md) - D6 to D11, closed by the design, and the assumptions
- [2-design/8-review.md](2-design/8-review.md) - the design review's findings and outcomes
- [3-build/1-prompt.md](3-build/1-prompt.md) - the prompt starting the build session
- [3-build/2-review-prompt.md](3-build/2-review-prompt.md) - the prompt the build's handover starts its review session on
- [3-build/3-test-coverage.md](3-build/3-test-coverage.md) - what the hand-run checks reach, and the gaps
- [3-build/4-review.md](3-build/4-review.md) - the builder's Build Notes and the build review's findings

## Review Status

| Stage        | Reviewed   | Findings               |
| ------------ | ---------- | ---------------------- |
| Requirements | 2026-12-15 | 6, all fixed           |
| Design       | 2026-12-15 | 8: 7 fixed, 1 rejected |
| Build        | 2026-12-15 | 1, fixed               |

---
created: 2026-12-15
updated: 2026-12-15
---

# Trimming The Sdd Route

After the requirements, the model suggests which later stages and documents a small feature can skip, and the user decides.

| Stage        | Reviewed   | Findings                            |
|--------------|------------|-------------------------------------|
| Requirements | 2026-12-15 | 5: 3 fixed, 2 parked (D2, answered) |
| Design       | 2026-12-15 | 8, all fixed                        |
| Build        | 2026-12-15 | none                                |

## Files

- [1-requirements/1-requirements.md](1-requirements/1-requirements.md) - why the route is trimmed and what is in scope
- [1-requirements/2-acceptance-criteria.md](1-requirements/2-acceptance-criteria.md) - five checks run by hand in a fresh session
- [1-requirements/3-decisions.md](1-requirements/3-decisions.md) - D1 and D2, resolved
- [1-requirements/4-review.md](1-requirements/4-review.md) - the requirements review's five findings
- [2-design/1-prompt.md](2-design/1-prompt.md) - started the design session; spent
- [2-design/2-design.md](2-design/2-design.md) - goal, behaviour change, the build spec, build order
- [2-design/3-sdd-build-text.md](2-design/3-sdd-build-text.md) - the sdd edits a design-less build and its review read
- [2-design/4-sdd-routing-text.md](2-design/4-sdd-routing-text.md) - the size scale, the sizing stop and the index value
- [2-design/5-code-review-text.md](2-design/5-code-review-text.md) - the code-review edits taking the requirements as the spec
- [2-design/6-unit-tests.md](2-design/6-unit-tests.md) - a paper run of each changed workflow
- [2-design/7-decisions.md](2-design/7-decisions.md) - D3 to D5, closed by the design
- [2-design/8-review.md](2-design/8-review.md) - the design review's eight findings
- [3-build/1-prompt.md](3-build/1-prompt.md) - starts the build session
- [3-build/2-review-prompt.md](3-build/2-review-prompt.md) - starts the build's review session
- [3-build/3-test-coverage.md](3-build/3-test-coverage.md) - the paper runs re-walked against the built text, and the gaps
- [3-build/4-review.md](3-build/4-review.md) - the Build Notes and the build review, no findings

This spec is built after [tightening the sdd skill](../2026-12-15b-tightening-the-sdd-skill/index.md).

---
created: 2026-12-15
updated: 2026-12-15
---

# Tightening The Sdd Skill

A cold review of the sdd skill at commit a761062: 34 findings against four tests (clear, succinct, no duplication, works), and the fixes they call for.

| Stage        | Reviewed   | Findings                                  |
|--------------|------------|-------------------------------------------|
| Requirements | 2026-12-15 | 9: 6 fixed, 1 rejected, 2 parked (D5, D6) |
| Design       | skipped    | The findings name each file, line and fix |
| Build        | 2026-12-15 | 2: 2 fixed                                |

## Verdict On The Skill

The skill is not ready as it stands. Both paper runs reach the end, but three faults make an agent guess on the way:

1. F1: an open non-blocking decision has three different fates, depending on which file the agent read last.
2. F2: the build commits code the global git rule forbids, and nothing says whether the review session commits its fixes.
3. F3 and F4: the review checklists check things the format files never ask the author for, and one check contradicts its format file. Every run pays for these as findings.

## Files

- [1-requirements/1-requirements.md](1-requirements/1-requirements.md) - why the skill changes and what is in scope
- [1-requirements/2-findings-works.md](1-requirements/2-findings-works.md) - F1 to F13: gaps, contradictions and dead ends the two runs hit
- [1-requirements/3-findings-duplication.md](1-requirements/3-findings-duplication.md) - F14 to F22: rules with two homes, both quoted, and which keeps it
- [1-requirements/4-findings-clarity.md](1-requirements/4-findings-clarity.md) - F23 to F34: undefined terms, readability, and lines to cut
- [1-requirements/5-walkthrough.md](1-requirements/5-walkthrough.md) - the simple and complex runs step by step, and the checks that passed
- [1-requirements/6-acceptance-criteria.md](1-requirements/6-acceptance-criteria.md) - five checks run by hand on the edited skill
- [1-requirements/7-decisions.md](1-requirements/7-decisions.md) - D1 to D6, all resolved; D5 and D6 came from the review
- [1-requirements/8-review.md](1-requirements/8-review.md) - the requirements review's nine findings and their outcomes
- [2-design/decisions.md](2-design/decisions.md) - D7, raised by the build and taken by default
- [3-build/1-prompt.md](3-build/1-prompt.md) - the prompt starting the build session; there is no design stage
- [3-build/2-review-prompt.md](3-build/2-review-prompt.md) - the prompt the build's handover starts its review session on
- [3-build/3-test-coverage.md](3-build/3-test-coverage.md) - what the hand checks reach; no automated test covers a skill rule
- [3-build/4-review.md](3-build/4-review.md) - the Build Notes, then the build review's two findings and their outcomes

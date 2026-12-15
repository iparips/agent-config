---
created: 2026-12-15
updated: 2026-12-15
---

# Tightening The Sdd Skill

A cold review of the sdd skill at commit a761062: 34 findings against four tests (clear, succinct, no duplication, works), and the fixes they call for.

| Stage        | Reviewed | Findings |
|--------------|----------|----------|
| Requirements | no       |          |
| Design       | no       |          |
| Build        | no       |          |

## Verdict

Not ready. Both paper runs reach the end, but three faults make an agent guess on the way:

1. F1: an open non-blocking decision has three different fates, depending on which file the agent read last.
2. F2: the build commits code the global git rule forbids, and nothing says whether the review session commits its fixes.
3. F3 and F4: the review checklists check things the format files never ask the author for, and one check contradicts its format file. Every run pays for these as findings.

## Files

- [1-requirements/1-requirements.md](1-requirements/1-requirements.md) - why the skill changes and what is in scope, including the model suggesting which stages to skip
- [1-requirements/2-findings-works.md](1-requirements/2-findings-works.md) - F1 to F13: gaps, contradictions and dead ends the two runs hit
- [1-requirements/3-findings-duplication.md](1-requirements/3-findings-duplication.md) - F14 to F22: rules with two homes, both quoted, and which keeps it
- [1-requirements/4-findings-clarity.md](1-requirements/4-findings-clarity.md) - F23 to F34: undefined terms, readability, and lines to cut
- [1-requirements/5-walkthrough.md](1-requirements/5-walkthrough.md) - the simple and complex runs step by step, and the checks that passed
- [1-requirements/6-decisions.md](1-requirements/6-decisions.md) - D5 open; D1 to D4 resolved; one assumption

## Not Written Yet

No acceptance criteria: this spec holds the review and its decisions. `2-design/` and `3-build/` are empty.

---
created: 2026-12-15
updated: 2026-12-15
---

# Tightening The Sdd Skill

## Motivation

The sdd skill grew by one change at a time: stage folders, handovers, then one review per stage. A cold read against the manage-skill and text-generation skills found rules with several homes, three contradictions, and steps that name a file no step writes. Each costs a guess in every run, and the readers are Opus-class agents and the user, who both need the skill to scan.

## In Scope

- Settle the contradictions: F1, F2, F3, F5.
- Close the gaps the two paper runs hit: F4, F6 to F13.
- Give each duplicated rule one home and point the rest at it: F14 to F22.
- Define the terms used before their definition, and bring every file within the text-generation skill's limits: F23 to F29.
- Cut the lines an Opus-class agent would act the same without: F30 to F34.
- Let the model trim the route. Requirements are always written. After them, the model sizes the feature and suggests skipping any later stage or document that would add nothing, in one line with its reason, then waits for a yes. A build that hits a decision the requirements did not settle stops and writes the design it skipped.

## Out of Scope

- The spec-layout move out of SKILL.md, which already answers its 143 lines.
- The review-noise work in [making stage reviews pay](../../../1-upcoming/2026-12-15-making-stage-reviews-pay/1-index.md). F3 and F4 overlap its recommendations; settle them there or here, not both.

## References

### Task

- [2-findings-works.md](2-findings-works.md) - open first: the findings that change behaviour
- [5-walkthrough.md](5-walkthrough.md) - open when checking a fix against the run it belongs to
- skills/sdd/SKILL.md and skills/sdd/references/ - the files every finding cites, by line at commit a761062
- skills/code-review/references/self-review-template.md - open when touching F2, F9 or F11: the default build reviewer's contract
- AGENTS.global.md - open when touching F2 or F9: the Git and Skill Inputs sections

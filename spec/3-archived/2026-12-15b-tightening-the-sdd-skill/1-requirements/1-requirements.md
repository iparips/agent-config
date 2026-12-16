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
- Move the spec layout rules out of SKILL.md into artifacts-directory.md: D6. That leaves SKILL.md over the file limit, so Review A Stage's steps move to a reference file too: D7.

## Out of Scope

- The review-noise work in [making stage reviews pay](../../../1-ideas/2026-12-15-idea-making-stage-reviews-pay/1-index.md). F4's four sentences are added here, and that spec may later turn two into tables.
- Letting the model skip stages on a small feature, which is [trimming the sdd route](../../2026-12-15c-trimming-the-sdd-route/index.md). It is built after this spec, since both rewrite the same files.

## References

### Task

- [2-findings-works.md](2-findings-works.md) - open first: the findings that change behaviour
- [5-walkthrough.md](5-walkthrough.md) - open when checking a fix against the run it belongs to
- [7-decisions.md](7-decisions.md) - open before F1, F2, F4, F17, F18 or F27: the user's answers, and D5 and D6 from the review
- skills/sdd/SKILL.md and skills/sdd/references/ - the files every finding cites, by line at commit a761062, and decisions-file-format.md at f5a7953
- skills/code-review/references/self-review-template.md - open when touching F2, F9 or F11: the default build reviewer's contract
- AGENTS.global.md - open when touching F2 or F9: the Git and Skill Inputs sections
- skills/manage-skill/SKILL.md - open when touching F28: the canonical section order and the 15-line bar for a reference file
- [8-review.md](8-review.md) - open when a finding's fix reads oddly: the requirements review changed five of them

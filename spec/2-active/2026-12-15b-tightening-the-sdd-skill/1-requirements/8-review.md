---
created: 2026-12-15
updated: 2026-12-15
---

# Review Notes

## Requirements Review

2026-12-15. Reviewer's verdict: not ready, three checks failing. Now: ready. The two findings parked as D5 and D6 were answered the same day.

### Req-1: F1's fix builds the option D1 rejected [fixed]

2-findings-works.md F1 said "keep the Rules version", defaulting at the stop. 7-decisions.md D1 says "Default at the end of the stage, not at the stop". F2's fix widened the git exception to the build alone, where D2 covers the review session too.

Fixed: both fixes now cite their decision and say what it says.

### Req-2: The spec-layout move cannot be found [parked]

1-requirements.md put "the spec-layout move out of SKILL.md" out of scope and the decisions file assumed it lands first. A grep of spec/ finds no spec for it, the repo has one branch, and skills/sdd/SKILL.md is still 143 lines.

Parked: D6 in 7-decisions.md, since answered. The out-of-scope bullet and the assumption are gone, and the move is in scope.

### Req-3: F5 and F15 give one step two fixes [fixed]

2-findings-works.md F5 has build-workflow.md step 6 write the review prompt where the spec has none. 3-findings-duplication.md F15 had the same step say "hand over per Rules" and no more.

Fixed: F15 keeps the prompt-writing clause and points at Rules for the rest.

### Req-4: F1 misses three places an open decision survives [fixed]

skills/sdd/references/2-design/review-checklist.md:9 says "resolved or named non-blocking", 2-design/prompt-format.md:47-48 says "Which decisions are the agent's to close", and 3-build/build-workflow.md:7 "stops the build only if it is blocking".

Fixed: all three are in F1's Where list.

### Req-5: Nothing says what a decision raised during the build does [parked]

build-workflow.md:7 leaves a non-blocking decision open past the build, and D1 says none leaves its stage open. The build has no pause for answers.

Parked: D5 in 7-decisions.md, since answered.

### Req-6: F29 names six hard-wrapped files and there are nine [fixed]

unit-tests-format.md lines 3-8, review-notes-format.md lines 3-5 and pr-description-format.md lines 3-5 are wrapped too.

Fixed: F29 lists all nine, and its title counts ten files with SKILL.md.

### Req-7: F28 edits a file References does not list [fixed]

4-findings-clarity.md F28 restates manage-skill's 15-line bar, and skills/manage-skill/SKILL.md was not under References.

Fixed: added under Task.

### Req-8: The design-prompt check fails on a simple feature [fixed]

6-acceptance-criteria.md's second check did not say which size of feature, and 1-requirements/workflow.md:14 writes a design prompt only for a complex one.

Fixed: the check names a simple feature, and F6's fix says the trigger writes the prompt whatever the size.

### Req-9: F22 misses a fourth copy of "120 lines" [rejected]

skills/sdd/references/2-design/review-checklist.md:20 says "within 120 lines, the text-generation skill's limit".

Rejected: the checklist is the only file the reviewer is handed, and the line names its owner. The number stays so the check can be run.

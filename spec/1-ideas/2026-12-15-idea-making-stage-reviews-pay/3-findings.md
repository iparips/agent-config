# Findings

## The Reviews Earn Their Place

A fifth of findings are blockers, and the few spec defects that reached the build were minor. The design review in particular stops build stalls: missed construction sites, imports that break a commit, tests that fail lint. Without it, each would surface mid-build in a session with less context to fix it.

Precision is high. 4% rejected, and half of those were the reviewer correctly applying a rule the user had waived without the spec saying so.

## Value Comes From Execution, Not Reading

Nearly every blocker cites a scratch test, a bundle, a lint run or a tool's flags. The prompt's line "run a scratch test rather than reasoning about it" is the part that pays. Reading-only checks produce mostly gaps and housekeeping.

The two blockers found outside the checklist (2026-12-15c Des-9, Des-10) were judgement about behaviour, which the checklist does not ask for. The prompt confines the reviewer to the checklist, so this kind of finding depends on the reviewer volunteering it.

## The Verdict Carries No Signal

26 of 26 rounds said not ready. With housekeeping checks in the list, some finding always exists, so not ready is guaranteed. The verdict cannot tell the user whether a round found a broken bundle or a stale line number; only reading the findings can.

## Where The Noise Comes From

Housekeeping is about 30% of findings and has four sources.

- The skill's own rules. The index must list every file, but review.md and the next prompt are written after the review. Six rounds fixed this by writing the review file itself.
- Volatile citations. Specs carry line numbers and exact counts, which drift between stages and between sub-specs building in parallel. Most drift findings changed no decision.
- Mechanical checks done by a model. File length, index completeness and dated resolved markers need a script, not a subagent.
- Missing context. The reviewer cannot see a user directive given in a prompt rather than a decision, so it flags a sanctioned worktree. It also cannot tell a check its environment blocked from a failed one.

## The Author Keeps Missing The Same Gaps

The unit-test plan gap appears in 10 of 13 design reviews and the stale-doc text gap in 8. The checklist names both, so the author knows the rule but does not check it. The review is acting as the author's checklist. A structured artefact the author fills, such as a method-to-test table, would move the catch upstream and make the reviewer's check a comparison.

## Sub-specs Need A Cross-check

2026-12-14b ran five sub-specs in parallel. Their reviews caught naming conflicts between siblings (StreamMedians describe against describeFigures, in sub-specs 3 and 5) and shared-file collisions (run/ and provider/). Each review also wrote notes for the parent spec, which no session may edit. Those notes have no owner and no sweep, so some may be lost.

## One Round Leaves Reshapes Unreviewed

Two specs changed shape after their review: 2026-12-14 when the user resolved D1, and 2026-12-15b when D14 was added. Neither was re-reviewed. The one-round rule is right for cost, but a decision that reshapes the spec is when a second read pays.

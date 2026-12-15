---
created: 2026-12-15
updated: 2026-12-15
---

# Design: Reviewing A Build

## Goal

The build's stage review moves into a review session of its own, started by the build's handover on a prompt the design stage writes. That session runs the code-review skill's Self-Review, which gains rule, suppression, line-move and gate checks and reads the repo's own review rules and tooling.

The change is text in two skills and one obsidian-tyto file. The replacement text lives in the topic files:

- [3-review-prompt-format.md](3-review-prompt-format.md) - the new format file that starts the review session
- [4-sdd-text.md](4-sdd-text.md) - every edit to the sdd skill and its references
- [5-code-review-text.md](5-code-review-text.md) - every edit to the code-review skill and its self-review template
- [6-obsidian-tyto-text.md](6-obsidian-tyto-text.md) - the Skill Inputs row, the tooling heading and the one stale line, pasted into the second repo
- [7-decisions.md](7-decisions.md) - D6 to D11, which this design closes

## Behaviour Change

| Concern                       | Today                                 | New                                                                                   |
| ----------------------------- | ------------------------------------- | ------------------------------------------------------------------------------------- |
| Who reviews the build         | The building session, on its own diff | A review session in its own tab, titled Build Review - spec                           |
| Builder's last act            | Self-Review, then its report          | A green gate, Build Notes, commit the spec folder, start the review tab               |
| How the review session starts | Not applicable                        | new-agent-tab on 3-build/review-prompt.md, written beside the build prompt            |
| Simple feature's build review | Self-Review in the one session        | The one session writes the review prompt and hands over, as a complex build does      |
| Build Review section and map  | Written by the builder                | Written by the review session                                                         |
| Build Notes                   | None                                  | Builder's section in 3-build/review.md: base commit, gate, departures from the design |
| What the review diffs         | The branch                            | Base commit named in Build Notes to the working tree; the branch where there are none |
| Rules the builder loads       | Only those the user's prompt names    | code-generation and code-unit-tests, named in the build prompt                        |
| Rules Self-Review checks      | One optional Rules line               | A workflow step loads both skills; a Rules row checks every changed file              |
| Suppressions                  | Unchecked                             | A Suppressions row, against the repo's review rules; not applicable where it has none |
| Fixes that only move lines    | Unchecked                             | A Line moves row, a judgement against readability                                     |
| Gate                          | Not run by Self-Review                | A Gate row, the repo's gate command, run on the final tree                            |
| Where a repo's rules live     | Nowhere a skill looks                 | A code-review.review_rules row in Skill Inputs, naming a doc                          |
| Where a repo's tooling lives  | Nowhere a skill looks                 | A Review Tooling heading in the repo's AGENTS.md                                      |

## How The Review Session Starts

A format of its own, references/3-build/review-prompt-format.md, not review-prompt.md generalised. D6 holds why.

- Written by the session that writes the build prompt, per D7: the design session at a complex feature's handover, or a simple feature's own session once its build is green.
- Started by the builder's handover: once the gate is green and the Build Notes are written, it commits the spec folder alone and runs new-agent-tab on 3-build/review-prompt.md, titled Build Review - spec, per D11. That is its last act: the builder sits idle after it, so the two tabs never edit the tree at once, which is the hazard new-agent-tab's one-tab rule guards. The build's uncommitted code is the review's input, not a clash.
- Reads: the sdd skill, whose Review A Stage it runs; the spec folder, Build Notes last, before the code; the diff from the base commit; the repo's review rules and Review Tooling heading through Self-Review's preflight.
- Writes: the Build Review section of 3-build/review.md, 3-build/test-coverage.md, the Build row and file links in index.md, a parked finding's decision in 2-design/decisions.md, and code fixes. It leaves Build Notes as the builder wrote them.
- Fixes: each finding it verifies as real and can fix without a design change, then runs the gate again. A finding needing a design change or the user's approval, such as a suppression no answered decision names, is parked.
- Ends at Review A Stage's report. No next stage, so no handover; it commits nothing.

## Build Order

Each step leaves the tree consistent. Commit when the user asks; the user groups the commits. The first three edit text; the checks under each are run by hand.

1. code-review, per [5-code-review-text.md](5-code-review-text.md). Check: every check row named in the template appears once; the Preflight names the variable and the heading exactly as 6-obsidian-tyto-text.md does.
2. sdd, per [3-review-prompt-format.md](3-review-prompt-format.md) and [4-sdd-text.md](4-sdd-text.md): the new format file, then 3-build/prompt-format.md, review-notes-format.md, artifacts-directory.md, review-prompt.md and SKILL.md, as one step, since the build prompt format and Review A Stage contradict each other until both land. Check: every relative link in the new file resolves, and grep -rni "self-review" skills/sdd returns only lines naming the code-review skill's Self-Review as run by the review session, none saying the builder runs it.
3. obsidian-tyto AGENTS.md, per [6-obsidian-tyto-text.md](6-obsidian-tyto-text.md). This edits a second repo, beside this one. Check first that git status there shows AGENTS.md unmodified; stop and ask if not, since another session may be working there. Leave the edit uncommitted there too.
4. Whole-change checks: every edited file passes the text-generation skill's Formatting section; no edited file grew past 120 lines unless it already was; grep -rn "/Users/" skills/code-review skills/sdd finds nothing new.

The acceptance criteria need a real obsidian-tyto build begun after this ships, so they run on the next one, not in this build.

## Out Of Scope

- sdd/SKILL.md is 142 lines today, over the 120-line limit, and grows by about two. Splitting it is its own piece of work.
- The code-review description's triggers. Review A Stage reaches Self-Review by name, so no new trigger is needed there.
- Existing specs whose build prompts still name Self-Review. They are history, read as written.

## References

- [1-requirements/1-requirements.md](../1-requirements/1-requirements.md) and [3-decisions.md](../1-requirements/3-decisions.md) - D1 to D5
- skills/sdd/SKILL.md: lines 30 and 34 (glossary), 75 (handover), 110 (Write Design step 7), 112 to 124 (Review A Stage), 126 to 136 (Write Implementation Prompt)
- skills/sdd/references/3-build/prompt-format.md: lines 27, 31, 58 to 59
- skills/sdd/references/review-notes-format.md: lines 9 to 14, 22 to 26
- skills/sdd/references/artifacts-directory.md: lines 38 to 45
- skills/sdd/references/review-prompt.md: line 3
- skills/code-review/SKILL.md: lines 21 to 26 (Preflight), 28 to 32 (Glossary), 48 to 57 (Self-Review), 64 (Rules)
- skills/code-review/references/self-review-template.md: lines 3, 30, 39 to 46, 48 to 56
- obsidian-tyto AGENTS.md: lines 35 to 38 (Skill Inputs), 86 to 109 (Build), 118 (suppression rule)

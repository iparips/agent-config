---
created: 2026-12-15
updated: 2026-12-15
---

# Decisions

## Decisions

### D5: On a small feature, may the model suggest skipping the build's review too? [open]

Settled by the user: requirements are always written. After them, the model sizes the feature, and where a later stage or document would add nothing, it suggests skipping it, in one line with the reason, and waits for a yes. Going straight from requirements to build is the usual case.

What is still open is the last step. Today every build ends by starting a second session that reads the code cold and fixes what it finds.

Scenario: you ask for the missing "PR overview" trigger in the sdd skill's description, a one-line edit. The model writes five lines of requirements and suggests skipping the design.

- Review always runs: the model makes the edit, commits it, and a review session opens, reads one line, and reports no findings.
- Review can be skipped: the model also suggests skipping the review, makes the edit, and reports the diff for you to read.

| Option                | Cost                                                         |
|-----------------------|--------------------------------------------------------------|
| Review always runs    | A second session for a change you can read in a minute       |
| Review can be skipped | A model that misjudges size ships code no fresh reader saw   |

The rest of the build does not depend on it.

Recommend review always runs: a wrong "small" call costs most in code, and the review is the only step that would catch it.

### D1: What becomes of a non-blocking decision the user leaves unanswered? [resolved 2026-12-15]

Default at the end of the stage, not at the stop. The user: they talk each decision through in turn, so a first answer covering one decision must not settle the rest. An unanswered non-blocking decision stays open while the conversation runs, and takes its recommendation only when the user tells the session to go on to the stage's review and handover. No decision leaves its stage open.

A stage writes its open decisions to `decisions.md` and stops once for answers. Three files disagree on a non-blocking one the user skips: F1.

Scenario: requirements raise "should the export include archived notes?", non-blocking, recommending no. The user answers the two blocking decisions and skips it.

- Default at the stop: the file marks it resolved, taken by default, and the design session reads a settled no.
- Design closes it: it stays open, and the design session chooses, possibly yes, without the user seeing the choice until the design review.
- Open to the build: it is still open in the build prompt, and the builder picks whichever is easier to code.

| Option              | Cost                                                                    |
|---------------------|-------------------------------------------------------------------------|
| Default at the stop | A skipped decision is settled without a second look                     |
| Design closes it    | The design prompt must list whose turn each decision is                 |
| Open to the build   | A builder makes a product choice, and the build review cannot check it  |

Blocks F1 and half of F16, and through them four files: Rules, both checklists' decision checks, and both prompt formats.

### D2: Which sessions may commit code? [resolved 2026-12-15]

Build and review both commit. The user. The build keeps one commit per design step, the review session commits its fixes and its spec files, and the global git exception widens to cover both.

The build makes one commit per design step, and each must pass the repo's gate, its pre-review check command. The global git rule lets the sdd skill commit a spec folder and nothing else. The review session then fixes code, and no rule covers those fixes: F2.

Scenario: a build of four steps, then a review that fixes two findings.

- Build and review both commit: four build commits and one review commit, and the checkout is clean when the user returns.
- Build commits, review does not: four build commits, and the two fixes, the review notes and the index wait in the working tree as one diff to read.
- Nothing commits: all six changes wait in the tree, and the review has no base commit to diff from.

| Option                         | Cost                                                         |
|--------------------------------|--------------------------------------------------------------|
| Build and review both commit   | The review's fixes land unread                               |
| Build commits, review does not | A dirty tree after every build, until the user commits       |
| Nothing commits                | Loses the green-commit-per-step rule and the review's base   |

Blocks F2, and the wording of the global git exception.

### D3: The design review asks for four things the author was never told to write: fix that now, or wait for the review spec? [resolved 2026-12-15]

Fix now. The user. This build adds one sentence per check to the file that tells the author what to write, and the making-stage-reviews-pay spec may later rewrite two of them as tables.

The skill has one file telling the author what a design holds and another telling the reviewer what to check, and four checks have no matching ask: F4. Example: review-checklist.md says the test plan "names the test file each lands in", and unit-tests-format.md never asks for test files. So every design is written without them, reported, then fixed.

The four things the reviewer asks for:

- Where each existing caller of a changed constructor gets its new argument.
- Which test file each planned test goes in.
- Replacement text for any doc the change makes out of date.
- A note in the index that the design prompt has been used.

| Option  | Cost                                                         |
|---------|--------------------------------------------------------------|
| Fix now | The second spec rewrites two of the four sentences           |
| Wait    | Four known findings on every design until that spec is built |

### D4: How does a sub-spec run? [resolved 2026-12-15]

A Rules line. The user, taking the recommendation: the stage-reviews spec's recommendation 8 already plans sub-spec work, and a workflow written now would be rewritten by it.

A spec that grows sub-features keeps its requirements and puts each sub-feature in `2-sub-specs/`, with design and build folders of its own. The layout is specified, and no workflow says who splits or what each sub-spec runs: F27.

Scenario: a design session finds the feature is really three, and splits it.

- A Rules line: each sub-spec runs Write Design and Build as a spec of its own, and the session that split writes each `index.md`.
- A workflow: a Split A Spec section with its own triggers, steps and prompt handling.

| Option       | Cost                                                            |
|--------------|-----------------------------------------------------------------|
| A Rules line | Leaves the order and parallel runs of sub-specs to judgement    |
| A workflow   | Ten or more lines in a SKILL.md already over its limit          |

The rest of the build does not depend on it.

## Assumptions

- The spec-layout move out of SKILL.md lands before this build. If it lands after, every SKILL.md line number in the findings shifts, and the builder finds each rule by its quoted text instead.

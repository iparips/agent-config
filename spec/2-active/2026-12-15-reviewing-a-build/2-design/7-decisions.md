---
created: 2026-12-15
updated: 2026-12-15
---

# Decisions: Reviewing A Build (Design)

D1 to D5 are in [../1-requirements/3-decisions.md](../1-requirements/3-decisions.md). The design prompt named D6 and left any other decision the design raised to the design session; it closed all six.

## Decisions

### D6: What prompt starts the build's review session? [resolved 2026-12-15]

A format of its own, references/3-build/review-prompt-format.md, producing 3-build/review-prompt.md. Closed by the design session, per the design prompt.

The review session needs a prompt file to start from, and the requirements and design reviewers' prompt, review-prompt.md, is the obvious one to stretch.

Scenario: the review session starts and reads its prompt.

- Own format: a short block telling it to run Review A Stage for a build, and which files it may write.
- review-prompt.md generalised: the same block requirements and design reviewers get, saying to leave the repo as found and report back, with a build exception telling it to write, fix and record.

| Option                    | Cost                                                                              |
| ------------------------- | --------------------------------------------------------------------------------- |
| Own format                | One more format file                                                              |
| review-prompt.md, widened | Every requirements and design reviewer reads an exception reversing its main rule |

The subagent reviewer is read-only and hands its findings back. The review session judges, fixes and records them itself, so the two briefs share a sentence at most.

### D7: Who writes 3-build/review-prompt.md, and when? [resolved 2026-12-15]

The session that writes the build prompt, beside it. Closed by the design session.

A builder often never loads the sdd skill, so it cannot write a prompt to the skill's format.

Scenario: a complex feature's build goes green.

- Written at design handover: the builder finds the file waiting and only starts it.
- Written by the builder: the build prompt has to teach it the format, or the builder loads sdd at the end of a long build.

| Option                    | Cost                                                                 |
| ------------------------- | -------------------------------------------------------------------- |
| At design handover        | The prompt exists before the build, unused if the build is abandoned |
| By the builder at the end | The build prompt grows, or the builder's context takes a whole skill |

A simple feature's single session writes it once its build is green, since it has the skill loaded.

### D8: Does a simple feature's build review run in its own session? [resolved 2026-12-15]

Yes. Closed by the design session, since D5's reasons hold for any build.

Scenario: a one-package change built in the session that wrote its requirements and design.

- Own session: a Review tab reads the build cold, as for a complex feature.
- Same session: the session that wrote the requirements, design and code reviews its own work.

| Option       | Cost                                                             |
| ------------ | ---------------------------------------------------------------- |
| Own session  | A second tab for a small feature                                 |
| Same session | The anchoring D5 removed, on the builds that are easiest to rush |

### D9: What does the review session diff? [resolved 2026-12-15]

From the base commit the Build Notes record to the working tree. Closed by the design session.

obsidian-tyto builds on main and leaves finished work uncommitted, so there is no branch to diff and part of the change is in the working tree.

Scenario: a build of three commits plus uncommitted work.

- Base in Build Notes: the reviewer sees every changed line.
- Branch diff: the reviewer sees nothing, or only the committed part.

| Option              | Cost                               |
| ------------------- | ---------------------------------- |
| Base in Build Notes | The builder records one hash       |
| Branch against main | Misses the change entirely on main |

Where no Build Notes exist, as when the user asks for Self-Review directly, the branch's diff against its merge base still applies.

### D10: What are the repo's declarations called? [resolved 2026-12-15]

A code-review.review_rules row in Skill Inputs, and a Review Tooling heading in AGENTS.md. Closed by the design session.

D2 settled that a row and a heading exist; the names are what a repo writes and the skill reads. The row follows the dotted names sdd already uses, such as sdd.work_lifecycle_stages. The heading names its reader, so a repo's existing Build section is left alone.

### D11: What is the review session's tab titled? [resolved 2026-12-15]

Build Review - spec, in place of the Review - spec that D5's recommendation named. Closed by the design session.

The user's global config and new-agent-tab both say a tab title opens with its sdd stage, and Review is not a stage.

Scenario: the user scans their tabs for one feature.

- Build Review: the four tabs read Requirements, Design, Build, Build Review, and both rules hold as written.
- Review: a fourth title outside the rule, and the user's global config needs a new rule, which it asks to be consulted on first.

| Option       | Cost                                                         |
| ------------ | ------------------------------------------------------------ |
| Build Review | A longer title                                               |
| Review       | An edit to the user's global config and new-agent-tab's help |

## Assumptions

- obsidian-tyto's AGENTS.md is unmodified when the build reaches it. If another session has it open, the build stops at step 3 and asks.

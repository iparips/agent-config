---
created: 2026-12-15
updated: 2026-12-15
---

# Decisions: Reviewing A Build

## Decisions

### D1: Does the build review run in a fresh reviewer? [resolved 2026-12-15]

Yes, as requirements and design do. Whether that reviewer is a subagent or a session of its own is D5. The user: add a build review step similar to the requirements and design reviews.

### D2: How does a repo declare its review rules? [resolved 2026-12-15]

Both, with distinct jobs. The Skill Inputs row names the doc holding the repo's review rules, which the reviewer reads. A heading in the repo's AGENTS.md points an agent at the repo-specific tooling: how to run the gate, the health report and the like. The user: go with the row, and add the heading.

The skills need to find a repo's gate command, its suppression policy and any review rule of its own, without each skill guessing where a repo keeps them.

Scenario: a reviewer starts on an obsidian-tyto build and needs to know that an eslint-disable comment needs a decision the user answered.

- Skill Inputs row: AGENTS.md's Skill Inputs table carries a code-review row naming the doc, and the reviewer reads that doc.
- Fixed heading: the reviewer reads a section titled Review Rules in the repo's AGENTS.md.

| Option           | Cost                                                                           |
| ---------------- | ------------------------------------------------------------------------------ |
| Skill Inputs row | One more row per repo; the rules can live in any doc, such as CONTRIBUTING.md  |
| Fixed heading    | A second lookup mechanism beside Skill Inputs; the rules must sit in AGENTS.md |

Blocks the design of code-review's preflight and the obsidian-tyto change.

Recommend the Skill Inputs row: it is how sdd and code-review already resolve per-repo values, and a missing row can default to "no repo rules" and be said once.

### D3: Who writes the build's test-coverage file? [resolved 2026-12-15]

The reviewer. The user: drop the builder's self-review and have the separate build review do it, to cut the double-up.

Today the builder's self-review writes 3-build/test-coverage.md, a branch-by-branch map of what the tests reach. With a fresh reviewer, either could.

Scenario: a build finishes green and the reviewer subagent starts.

- Reviewer writes it: the coverage map is the reviewer's own reading of what the tests reach, and the builder's context is spared.
- Builder writes it: the reviewer compares the builder's map against the code, and finds less to write.

| Option          | Cost                                                                      |
| --------------- | ------------------------------------------------------------------------- |
| Reviewer writes | The reviewer's token budget grows by the largest artefact in the stage    |
| Builder writes  | The map carries the builder's anchoring, which the review exists to avoid |

Recommend the reviewer: what the tests reach is the claim a cold reader should make.

### D4: Does the builder still run any review before the reviewer? [resolved 2026-12-15]

Gate only, plus build notes. The user, as for D3.

The builder's last act today is Self-Review. With a reviewer subagent, the builder could stop at the green gate or still check its own work first.

Scenario: a build's last commit passes verify.

- Gate only: the builder's last check is the repo's gate passing, such as obsidian-tyto's bun run verify. It writes its build notes, the departures from the design and why, and hands over without reviewing its own diff.
- Both: the builder self-reviews, fixes, then starts the reviewer.

| Option    | Cost                                                  |
| --------- | ----------------------------------------------------- |
| Gate only | The reviewer finds what the builder could have caught |
| Both      | Two reviews per build, the first anchored             |

Recommend gate only, plus build notes: the requirements and design authors do not self-review before their reviewer either.

### D5: Does the build review run as a subagent or as a session of its own? [resolved 2026-12-15]

Its own session, a Review - <spec> tab started by the build's handover. The user: go with the recommendation. Why:

- It removes the anchoring. A subagent hands its findings back to the builder, who then judges them against code it wrote and meant; a separate session decides what is real without that pull.
- It gives each file one writer. The reviewer writes the Build Review section and test-coverage.md, and the builder writes only its build notes, so nothing is written by one session and judged by another.
- It puts the fix where the judgement is. A cosmetic split or an unapproved suppression is a judgement against the design, and the reviewer is the session reading the design cold.
- It is watchable. A tab can be followed and steered, where a subagent shows only its summary.
- The cost is a tab per spec, and fixes made by a session that did not write the code. The build notes carry the builder's reasoning across, which keeps that cost small.

Requirements and design reviews run in a subagent of the authoring session, which then verifies and fixes the findings. The user's D3 answer speaks of a separate build review session.

Scenario: a build's last commit passes verify.

- Subagent: the building session starts the reviewer, then verifies and fixes its findings with the build still in context.
- Own session: the building session hands over, as between stages, and a Review - <spec> tab reviews, fixes the real findings and records them.

| Option      | Cost                                                                                  |
| ----------- | ------------------------------------------------------------------------------------- |
| Subagent    | The builder judges the findings against its own work, the anchoring the review avoids |
| Own session | One more tab per spec; fixes land in a session that did not write the code            |

Blocks Review A Stage's build path and the build prompt's last instruction.

Recommended its own session.

## Assumptions

- The review session can start from a handover like any other stage, through new-agent-tab and a 3-build review prompt. If one tab per checkout blocks it because the build tab is still open, the build session's handover must be its last act, as Rules already require.
- The review session fixes the real findings and parks any that need a design change for the user, as Review A Stage does today. If the user wants fixes left to the builder, the review stops at its notes.
- The review session can run the repo's gate and tests. If a repo's tests need a service it cannot reach, it reports those checks as unverified.

---
created: 2026-12-15
updated: 2026-12-15
---

# Reviewing A Build

## Motivation

The sdd skill reviews requirements and design with a fresh reviewer in a subagent, because an author anchored on what they meant misses what a cold reader trips on. The build is exempt: the building session runs the code-review skill's Self-Review on its own branch. Nothing records why.

That gap now matters more. Repos such as obsidian-tyto fail lint, verify and CI on every code-health finding, so a build cannot finish with one outstanding. The gate cannot tell a genuine fix from a cosmetic one. Its two blind spots are a suppression comment and a fix that only moves lines, and the builder is the one with a reason to reach for both.

The rules that would catch them are loaded loosely. Self-Review's workflow never loads code-generation or code-unit-tests; one optional line in code-review's Rules mentions them. The build prompt names neither, so a builder loads them only when the user's prompt says so.

Some of the rules are the repo's, not the user's. Which gate runs, what counts as a suppression and who may approve one differ by repo. obsidian-tyto's AGENTS.md now holds its own suppression rule, and no skill points a reviewer at it.

## In Scope

- The build's stage review runs in a session of its own, handed over from the build as between stages, not in the building session or its subagent, as requirements and design do. The builder runs no self-review. Review A Stage, its glossary entry, the build prompt format, review-notes-format.md and artifacts-directory.md change to match, since each says the builder's self-review writes the notes or runs the review. review-prompt.md, which briefs only the requirements and design reviewers, gains a pointer to how the build's review starts.
- The builder's last act is a green gate and its build notes: a Build Notes section in 3-build/review.md, one entry per departure from the design and why. review-notes-format.md defines it.
- The reviewer writes the Build Review section and 3-build/test-coverage.md, and fixes the real findings. The prompt that starts the review session names what it may write, since review-prompt.md's reviewer writes nothing.
- The build review delegates its checks to the code-review skill's Self-Review rather than holding a copy. sdd owns when the review runs, who runs it and where it is recorded; code-review owns what is checked.
- Self-Review loads code-generation and code-unit-tests as a workflow step, and its checks table gains a Rules row checking every changed file against both.
- Self-Review's checks gain two rows: new suppressions, each matched to the decision approving it, and fixes that only move lines.
- The build prompt format names code-generation and code-unit-tests, so a builder loads them whatever the user's prompt says.
- Review guidance splits by owner. The skills hold what holds in any repo, and point a reviewer at the repo for the rest rather than restating it:
  - a code-review row in the repo's Skill Inputs table names the doc holding its review rules: what counts as a suppression, who approves one, and any review rule of its own;
  - a heading in the repo's AGENTS.md lists its tooling: the gate command, the health report and the like.
- obsidian-tyto adopts both: the row names the doc holding its suppression rule, and AGENTS.md gains the tooling heading over its existing verify and report commands; verify runs lint:fallow, so the gate needs no separate entry.

## Out Of Scope

- The ten recommendations in making-stage-reviews-pay stay with that note, including the two that touch the build: an execution pass (6) and severity tags on Self-Review findings (10). The build reviewer runs the gate because the repo names it, not as that pass.
- code-review's Produce a Review workflow, for someone else's branch.
- Review-rule declarations for repos other than obsidian-tyto, agent-config included.
- Enforcing the suppression rule in a repo's lint or fallow config.

## References

### Task

- [skills/sdd/SKILL.md](../../../../skills/sdd/SKILL.md) - open first; Review A Stage and the stage review glossary entry change
- [skills/sdd/references/3-build/build-prompt-format.md](../../../../skills/sdd/references/3-build/build-prompt-format.md) - open when changing what the build prompt names
- [skills/sdd/references/review-prompt.md](../../../../skills/sdd/references/review-prompt.md) - open when deciding whether the build reviewer reuses the requirements and design prompt; its stage placeholder allows only 1-requirements and 2-design
- [skills/sdd/references/review-notes-format.md](../../../../skills/sdd/references/review-notes-format.md) - open when moving the Build Review section to the reviewer and adding Build Notes
- [skills/code-review/SKILL.md](../../../../skills/code-review/SKILL.md) and [references/self-review-template.md](../../../../skills/code-review/references/self-review-template.md) - open when changing Self-Review's steps and checks table
- obsidian-tyto's AGENTS.md, section No Suppression Without The User's Decision, in the obsidian-tyto repo checked out beside this one - open when shaping the repo declaration; it is the first one

### Project

- [making-stage-reviews-pay](../../../1-ideas/2026-12-15-idea-making-stage-reviews-pay/1-index.md) - open when a change here could pre-empt one of its recommendations

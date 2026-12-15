---
created: 2026-12-15
updated: 2026-12-15
---

# Design Prompt: Reviewing A Build

Starts the design stage in a fresh session. Pass this file to new-agent-tab.

```text
Design the change specified in spec/2-active/2026-12-15-reviewing-a-build. Design only: change nothing under skills/, AGENTS.md or AGENTS.global.md, and nothing in the obsidian-tyto repo.

Read index.md, then 1-requirements/1-requirements.md, 3-decisions.md and 2-acceptance-criteria.md. D1 to D5 are resolved by the user: implement them, do not reopen them. Any decision the design raises is yours to write into 2-design/decisions.md.

The change: the build's stage review moves out of the building session into a review session of its own, which delegates its checks to the code-review skill's Self-Review. Self-Review gains rule, suppression and line-moving checks, and reads a repo's own review rules through a Skill Inputs row and its tooling through an AGENTS.md heading.

Load the sdd skill and run its Write Design workflow; it ends with the design review and the build handover. Conventions: this repo's AGENTS.md, and the manage-skill skill for any SKILL.md you plan to change. The repo has no code, so design-format.md's Behaviour sequence, Logging and Unit tests sections have no content here: drop them. Plan the build's checks as hand-run steps in the build order instead, against the acceptance criteria.

Verify before trusting, as read on 2026-12-15:
- skills/sdd/SKILL.md: the stage review glossary entry and Review A Stage step 1 are the only places the build review is routed to Self-Review.
- skills/sdd/references/review-notes-format.md, artifacts-directory.md and review-prompt.md each say the build's self-review writes the notes; review-prompt.md's stage placeholder allows only 1-requirements and 2-design.
- skills/code-review/SKILL.md mentions code-generation and code-unit-tests only in its Rules, line 64.
- No skill mentions suppressions.

The decision with teeth is how the review session starts. The build handover has to name a review prompt, which no format file defines yet: either a 3-build review prompt format, or review-prompt.md generalised to the build. Say which, and what the review session reads, writes and fixes.

Secondary: the obsidian-tyto adoption. Design its Skill Inputs row and tooling heading as text the build pastes in, and note that the build edits a second repo.

If the spec is wrong, fix it in this spec's files and say so, rather than designing around it.
```

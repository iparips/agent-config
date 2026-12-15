---
created: 2026-09-16
updated: 2026-09-16
---

# Implementation Prompt

Paste the block below into a fresh session to build this spec.

```text
Build the spec in spec/2-active/2026-09-16-negotiating-spec-paths of the agent-config repo.
The sdd skill hardcodes two spec layouts because its work directory is an
absolute path outside the repo. Making that path repo-relative, plus two layout
rows, replaces both layouts with one.

Read 1-index.md, 2-requirements.md and 3-decisions.md first, then 6-tasks.md for
the build order. Read 5-design.md before commit 1, which is the commit it mostly
describes. 4-acceptance-criteria.md holds the checks afterwards.

You are editing a skill, so load the manage-skill skill before touching any
SKILL.md: it owns the canonical structure and the portability rules this change
exists to satisfy. Load text-generation before writing prose. Repo conventions
are in README.md and AGENTS.global.md.

Verify three claims before trusting them. The preflight is said to read both a
workspace and a global AGENTS.md without stating which wins; confirm that, since
commit 1 adds the sentence that settles it. The Rules line is said to hardcode
chronological numbering, which contradicts the stage rule both repos already
follow. And work_dir is said to be used only for tracked stories, never for a
repo's own spec folder; confirm that before making it repo-relative, since every
use of it moves.

There is no test suite. Every check in 4-acceptance-criteria.md is a task given
to a fresh session, because a session that has read the skill this turn is not
the reader the rule is written for. Run what you can and say plainly which you
could not.

Watch one thing the spec cannot check for you: whether a rule you have written
would change an agent's behaviour, or only reassure a reader. manage-skill calls
that the deletion test, and a layout rule that restates what the defaults already
do is the likely offender.

If the spec is wrong, fix the spec and say what changed. Do not build around it.
```

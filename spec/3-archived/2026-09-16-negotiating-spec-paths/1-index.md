---
created: 2026-09-16
updated: 2026-09-16
---

# Negotiating Spec Paths: Spec

The sdd skill carries two hardcoded spec layouts and no way for a project to
describe a third. It thinks there are two kinds of tree only because the work
directory is an absolute path outside whatever repo is in front of it.

- [2-requirements.md](2-requirements.md) - a work directory inside the repo, two layout rows, and the defaults
- [3-decisions.md](3-decisions.md) - what an absent categories row means, and which AGENTS.md level wins
- [4-acceptance-criteria.md](4-acceptance-criteria.md) - five checks, each a task given to a fresh session
- [5-design.md](5-design.md) - what the preflight, the Rules line and the categorised tree become
- [6-tasks.md](6-tasks.md) - three commits, the first two landing together
- [0-prompt-build.md](0-prompt-build.md) - the block to hand a fresh session that will build it

Ready for a fresh session. The work directory becomes a path inside the repo and
stays mandatory, so the notes vault is a repo like any other; an absent
categories row means no category layer, so the second layout becomes an example
rather than a definition; and a repo-level row beats a user-level one.

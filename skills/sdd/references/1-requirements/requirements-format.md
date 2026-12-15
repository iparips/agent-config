# Requirements File Format

Sections, in order, after the frontmatter block mandated in `../../SKILL.md` § Rules:

- Title: issue summary
- Motivation: problem and why we're solving it now
- In Scope: dot points outlining the work
- Steps to Replicate (bugs only)
- References: a link list, not a diagram, of the documents needed to work the story, each with a one-line "open when..." brief, in three sub-sections (see below)

The file is `1-requirements/requirements.md`. Open decisions and assumptions go in `decisions.md` beside it, and acceptance criteria in `acceptance-criteria.md`. See [../decisions-file-format.md](../decisions-file-format.md) and [acceptance-criteria-format.md](acceptance-criteria-format.md).

Out of Scope and Prerequisites and blockers are optional and default to omitted; in most stories they restate what In Scope and References imply. Never add one empty or as "None": an absent heading is not an unchecked one.

- Out of Scope: only to kill a reading someone actually proposed, or to hand work to a named sibling story. Not to list everything the story is not.
- Prerequisites and blockers: only where a dependency changes what can be built now (see below).

## Prerequisites and Blockers

One line per prerequisite: what it is, who owns it, and the state verified in the repo - branch name if unmerged, published version if released, plus the pinned version in the consuming repo. "Done" on a tracker is a claim, not a state (`../../SKILL.md` § Rules).

Test setup does not belong here. Accounts and seeded data go in the setup list in `acceptance-criteria.md`: they are arranged, not waited for.

## References Sub-sections

Three sub-headings, in this order:

- Task: this story alone - the tracker issue, sibling or blocking stories, prior attempts, the specific files the work touches.
- Project: the wider effort - design docs, investigations, decisions and plans shared with sister stories.
- Architecture: how the affected systems work, for the areas the change reaches.

Rules:

- Every entry is a link plus a one-line "open when..." brief.
- Omit an empty sub-heading; do not write "None" to hold the place.
- Place an entry in the narrowest category that fits: a doc explaining a system goes under Architecture even when this story is the only reason to read it.
- Task carries code anchors, not only documents. A known path replaces a search later; a document whose only job is to name a path should be the path itself.
- No work trackers, status pages, or ticket-status tables: prerequisite state is verified in the repo (`../../SKILL.md` § Rules), so a tracker read cannot change the design. Link the sibling story's own artefacts instead.

## Pruning References

The bar is impact on the work, not relatedness: keep an entry only if opening it would change what gets built or tested. Three to five per story is normal. Order by impact, highest first, and mark the top one "open first".

Cut, however on-topic they look:

- Orientation: a project index or overview restating Motivation.
- Adjacent-hop designs: keep the one pinning a contract this story must match, drop the rest.
- Second entries into the same document set: one link in is enough.
- Background investigations and error-rate baselines, unless an acceptance check compares against them.
- Anything whose brief hedges: "open for context" is not a reference.

## Link Form

Link between artefacts with relative paths. Code anchors are plain repo-relative paths to a file in the product repo.

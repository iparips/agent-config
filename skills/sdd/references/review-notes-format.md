# Review Notes Format

One file per spec, recording what each stage review found and what became of
each finding. It lets the user see at a glance whether a stage ended clean,
and lets a later session see why the spec reads the way it does.

## Location

`9-reviews.md` in the spec folder. It sorts last because each review runs
after the artefact it checks.

Every stage review's notes go here first, the build's self-review included. No
review writes a findings file of its own.

Past 120 lines, split it by stage into three files beside it:

- `9-reviews-requirements.md`
- `9-reviews-design.md`
- `9-reviews-build.md`

Each takes its stage's sections unchanged, and `9-reviews.md` is deleted. A
later review appends to its stage's file. The split stays flat rather than
taking the text-generation skill's folder shape, so the three sort together
under 9.

## Sections

Frontmatter, then one h2 per stage review run, in the order they ran:

- Requirements Review
- Design Review
- Build Review

Add a section when its review runs, never before, so a missing section means
that stage was never reviewed. A second round of the same stage gets its own
section, suffixed `(round 2)`.

Each section opens with one line: the date, the verdict the reviewer gave, and
whether the stage is now ready. The Build Review section holds the code-review
skill's self-review: its findings in the shape below, then its checks table,
open questions and pre-existing defects. It links the self-review's
test-coverage file, which stays a file of its own.

## A Finding

One h3 per finding, numbered within its stage (Req-1, Des-1, Build-1, so none
clashes with a decision's D number), carrying its outcome:

```markdown
### Req-2: Prerequisite named as unbuilt is half built [fixed]

Prerequisites says both cycles are open. Commit abc1234 closed the first;
grep finds only src/engine/edit-engine.ts still importing src/session.

Fixed: Prerequisites now names the one open cycle.
```

Outcome is one of:

- `[fixed]` - changed in the spec or code; the last line says what changed
- `[rejected]` - checked and not a real defect; the last line says why, with the evidence
- `[parked]` - only the user can settle it; the last line names the decision in `3-decisions.md` it became
- `[open]` - not yet acted on. A stage does not end with an open finding

Body: one or two sentences stating the finding and its evidence (path and
line, command output, or quoted text), then the outcome line. Order findings
as the reviewer ranked them, most serious first.

A review that found nothing still gets its section, with the verdict line and
"No findings."

## Showing It In The Index

Whether each stage was reviewed must be plain from the spec's `1-index.md`,
without opening this file. The index carries a status table directly under its
title, updated whenever a review runs or a finding changes outcome:

```markdown
| Stage        | Reviewed   | Findings                       |
| ------------ | ---------- | ------------------------------ |
| Requirements | 2026-12-10 | 4: 3 fixed, 1 parked (D7)      |
| Design       | no         |                                |
| Build        | no         |                                |
```

Every stage gets a row from the moment the spec is created, so a `no` shows
what is still owed. The index links the reviews file like any other, or each
of the three once it is split.

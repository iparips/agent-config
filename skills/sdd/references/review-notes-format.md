# Review Notes Format

One file per stage, recording what that stage's review found and what became of each finding.

## Location

`review.md` in the stage folder it reviews: `1-requirements/review.md`, `2-design/review.md`, `3-build/review.md`. The build's review session writes its findings here too. No review writes a findings file of its own.

Write the file when its review runs, never before, so a missing file means that stage was never reviewed. The builder's handover is a file of its own, per [3-build/handoff-to-review-format.md](3-build/handoff-to-review-format.md).

## Sections

Frontmatter, then one h2 per round, in the order they ran: Requirements Review, Design Review or Build Review. A second round gets its own section, suffixed `(round 2)`.

Each section opens with one line: the date, the verdict the reviewer gave, and whether the stage is now ready. The Build Review section holds what `<build_reviewer>` writes: its findings in the shape below, which it uses in place of its own, then its checks table, open questions and pre-existing defects. It links `review-test-coverage.md`, which the same session writes and which stays a file of its own.

## A Finding

One h3 per finding, numbered within its stage (Req-1, Des-1, Build-1, so none clashes with a decision's D number), carrying its outcome:

```markdown
### Req-2: Prerequisite named as unbuilt is half built [fixed]

Prerequisites says both cycles are open. Commit abc1234 closed the first; grep finds only src/engine/edit-engine.ts still importing src/session.

Fixed: Prerequisites now names the one open cycle.
```

Outcome is one of:

- `[fixed]` - changed in the spec or code; the last line says what changed
- `[rejected]` - checked and not a real defect; the last line says why, with the evidence
- `[parked]` - only the user can settle it; the last line names the decision in the stage's `decisions.md` it became
- `[open]` - not yet acted on. A stage does not end with an open finding

Body: one or two sentences stating the finding and its evidence (path and line, command output, or quoted text), then the outcome line. Order findings as the reviewer ranked them, most serious first.

A review that found nothing still gets its section, with the verdict line and "No findings."

## Showing It In The Index

Whether each stage was reviewed must be plain from the spec's `index.md`, without opening this file. Update its review table, per [index-format.md](index-format.md) § Status, whenever a review runs or a finding changes outcome.

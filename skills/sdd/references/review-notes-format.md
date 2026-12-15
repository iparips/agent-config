# Review Notes Format

One file per stage, recording what that stage's review found and what became of each finding.

## Location

`review.md` in the stage folder it reviews: `1-requirements/review.md`, `2-design/review.md`, `3-build/review.md`. The build's review session writes its findings here too, and the builder its Handoff to Review. No review writes a findings file of its own.

Write the file when its review runs, never before, so a missing file means that stage was never reviewed. The Handoff to Review is the one exception: the builder writes it at handover, so a `3-build/review.md` holding only the Handoff to Review means the review is still owed.

## Sections

Frontmatter, then one h2 per round, in the order they ran: Requirements Review, Design Review or Build Review. A second round gets its own section, suffixed `(round 2)`.

Each section opens with one line: the date, the verdict the reviewer gave, and whether the stage is now ready. The Build Review section holds what `<build_reviewer>` writes: its findings in the shape below, which it uses in place of its own, then its checks table, open questions and pre-existing defects. It links the test-coverage file the same session writes, which stays a file of its own.

## Handoff to Review

The builder's handover, an h2 above Build Review in `3-build/review.md`. It opens with one line: the date, the base commit the build started from, and the gate command that passed. The base is what the review diffs from, since a build on the main branch has no branch to diff.

Then one bullet per departure from the build spec: what the code does instead, and why. A build that followed it says "No departures."

Then a Findings cleared label line and one bullet per gate, report or repo-rule finding the build hit and fixed: the rule, the site and the fix. A finding fixed before its commit leaves no trace in the history, so this list is the review's only record of it. A build that cleared none says "No findings cleared."

```markdown
Findings cleared:
- max-lines-per-function, NoteWriter.applyEdits (src/edit/note-writer.ts): split the diff walk into DiffWalker.walk
```

The review session passes the Handoff to Review section to `<build_reviewer>`, and reads it before the code.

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

Whether each stage was reviewed must be plain from the spec's `index.md`, without opening this file. The index carries a status table directly under its title, updated whenever a review runs or a finding changes outcome:

```markdown
| Stage        | Reviewed   | Findings                       |
| ------------ | ---------- | ------------------------------ |
| Requirements | 2026-12-10 | 4: 3 fixed, 1 parked (D7)      |
| Design       | no         |                                |
| Build        | no         |                                |
```

Every stage gets a row from the moment the spec is created, so a `no` shows what is still owed. The index links each review file like any other.

A design the user agreed to skip reads `skipped` under Reviewed, with the reason under Findings, so it never reads as owed. No other stage is skipped.

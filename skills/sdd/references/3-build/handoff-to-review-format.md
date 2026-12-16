# Handoff to Review Format

The builder's handover to the build's review session: `3-build/handoff-to-review.md` in the spec folder. The builder writes it once the last commit's gate passes, and the review session leaves it as written.

## Sections

Frontmatter, then an h1, then one line: the date, the base commit the build started from, and the gate command that passed. The base is what the review diffs from, since a build on the main branch has no branch to diff.

Then one bullet per departure from the build spec: what the code does instead, and why. A build that followed it says "No departures."

Then a Findings cleared label line and one bullet per gate, report or repo-rule finding the build hit and fixed: the rule, the site and the fix. A finding fixed before its commit leaves no trace in the history, so this list is the review's only record of it. A build that cleared none says "No findings cleared."

```markdown
Findings cleared:
- max-lines-per-function, NoteWriter.applyEdits (src/edit/note-writer.ts): split the diff walk into DiffWalker.walk
```

## Who Reads It

The review session passes this file to `<build_reviewer>`, and reads it before the code. A `3-build/` folder holding this file but no `review.md` means the review is still owed.

# PR Description Format

MUST load the `text-generation` skill before writing or editing a PR
description. The rules below are PR-specific deltas on top of it. Keep the
whole thing scannable in under 30 seconds.

## Required Structure

1. Title: `<ISSUE-KEY>: <one-line summary>`
2. Issue link on its own line under the title:
   `Issue: [<ISSUE-KEY>](<url>)`. Never bare URLs.
3. `## Motivation`: 1-3 sentences - the problem and why now. No history, no
   narration.
4. `## Outline`: bullets of the behaviour changes the reviewer needs to know.
5. `## Test plan`: 1-3 bullets covering what's tested and how.

Title and issue lines each sit on their own line, separated by a blank line:

```
# <ISSUE-KEY>: <one-line summary>

Issue: [<ISSUE-KEY>](<url>)
```

## Brevity Rules

- The diff is the spec for what changed. No file-by-file tables, "files
  changed" lists, restated commit messages, or diff screenshots. Document the
  why and the behaviour the diff cannot show.
- One bullet per concept, not per artefact: three bullets each describing a new
  class collapse into one describing the concept they serve together.
- After the first draft, cut every sentence the heading or list label already
  says.
- Skip implementation rationale and conversational framing ("I added X
  because..."). State what changes; the reviewer reads the diff for how it was
  reached.

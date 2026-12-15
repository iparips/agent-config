---
created: 2026-12-15
updated: 2026-12-15
---

# New File: Build Review Prompt Format

The build pastes everything below the line into skills/sdd/references/3-build/review-prompt-format.md, verbatim. D6 holds why it is a format of its own, and D7 who writes the prompt.

## The File's Text

````markdown
# Build Review Prompt Format

The block that starts a build's review session: `3-build/review-prompt.md` in the spec folder. The build's handover passes it to a fresh session titled `Build Review - <spec>`, per ../../SKILL.md § Rules.

The session that writes the build prompt writes this one beside it: the design session at a complex feature's handover, or a simple feature's own session once its build is green. A builder may never load this skill, so the review prompt is written by a session that has, and the builder only starts it.

It is not [../review-prompt.md](../review-prompt.md). That one briefs a read-only subagent whose findings go back to the author to fix. The review session is reader and fixer at once: it judges the findings, fixes the real ones, records them and reports to the user.

## Required Structure

A one-line preamble outside the block, then the block below in a `text` fence. Substitute `<spec_folder>`, the spec folder as a path from the repo root, and add nothing else: anything the writer adds is their reading of the build, which the review exists to be free of.

```text
Review the build of the spec in <spec_folder>. You did not write this code: read it cold, against the spec.

Load the sdd skill and run its Review A Stage workflow for a build. The code-review skill's Self-Review owns the checks; Review A Stage owns verifying, fixing and recording what they find.

You may write the Build Review section of 3-build/review.md, 3-build/test-coverage.md, the Build row and file links in index.md, a parked finding's decision in 2-design/decisions.md, and the code fixes for findings you judge real. Leave the Build Notes section as the builder wrote it, and every other file as you found it.
```

## Length

The block above, filled. A longer one has started restating the spec or the review steps: cut back to it.
````

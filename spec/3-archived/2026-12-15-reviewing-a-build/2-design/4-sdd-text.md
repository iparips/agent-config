---
created: 2026-12-15
updated: 2026-12-15
---

# sdd Edits

Each edit replaces the named text whole. Lines are as read on 2026-12-15.

## SKILL.md

Frontmatter description: after "review the design", add "review the build", matching Review A Stage's triggers.

Glossary, Stage prompt (line 30): append one sentence.

```markdown
The build stage also holds `3-build/review-prompt.md`, which starts its review session.
```

Glossary, Stage review (line 34), replaced:

```markdown
- Stage review - the check that ends a stage, run by a reader who did not write it. For requirements and design, a reviewer in a subagent reads the spec against the stage's checklist. For a build, a review session of its own runs the code-review skill's Self-Review and fixes what it finds; the builder runs no review. See Review A Stage.
```

Glossary, Simple feature (line 33): "one whose stages run in a single session" becomes "one whose stages run in a single session, all but its build review".

Rules, handover (line 75): after the title examples, add `Build Review - searching by date` for a build's review session, then append:

```markdown
A build, simple or complex, hands over before its review rather than after it: once its gate passes, on `3-build/review-prompt.md`, which the session that wrote the build prompt wrote, or a simple feature's own session writes at that moment.
```

Write Design step 7 (line 110), replaced:

```markdown
7. Simple: build it in this session, following the design's build order, then write `3-build/review-prompt.md` per [review-prompt-format.md](references/3-build/review-prompt-format.md) and hand over per Review A Stage step 1. Complex: hand over per Rules, writing both build prompts per Write Implementation Prompt.
```

Review A Stage triggers (line 114): replace "Write Design or a simple feature's build" with "Write Design or a build, and a build's review session", and "review the build" after "review the design".

Review A Stage intro (line 116), last clause replaced: "a reviewer in a subagent reads the spec cold, or a review session reads the build cold."

Review A Stage step 1 (line 118), replaced:

```markdown
1. For a build, the building session runs none of these steps. Once the repo's gate passes, it writes its Build Notes per [review-notes-format.md](references/review-notes-format.md) and hands over per Rules on `3-build/review-prompt.md`. The review session runs the code-review skill's Self-Review in place of step 2, then steps 3 to 7, running the gate again after its last fix.
```

Review A Stage step 5 (line 122), second sentence replaced: "For a build, Self-Review's findings and checks go in the Build Review section, not a file of their own."

Write Implementation Prompt (line 132), replaced:

```markdown
Write `3-build/prompt.md`, per [prompt-format.md](references/3-build/prompt-format.md), and `3-build/review-prompt.md` beside it, per [review-prompt-format.md](references/3-build/review-prompt-format.md).
```

## references/3-build/prompt-format.md

Item 3 (line 27), replaced:

```markdown
3. A pointer to the repo's own conventions, by file, and to the code-generation and code-unit-tests skills, loaded before the first commit. Never a copy of them.
```

Item 7 (line 31), replaced:

```markdown
7. The build's last act: once the repo's gate passes, write the Build Notes section of `3-build/review.md` per this skill's review notes format, commit the spec folder alone, and start the review session on `3-build/review-prompt.md`, titled `Build Review - <spec>`. No self-review. The build session may never load this skill, so the prompt is where its handover is named.
```

What Only the Prompt Can Say, last bullet (lines 58 to 59), replaced:

```markdown
- That the build ends at a green gate and its notes, then hands over to a review session. Nothing in the folder names that handover.
```

## references/review-notes-format.md

Location (lines 9 to 11), last two sentences replaced: "The build's review session writes its findings here too, and the builder its Build Notes. No review writes a findings file of its own."

Location (line 13), append: "Build Notes are the one exception: the builder writes them at handover, so a `3-build/review.md` holding only Build Notes means the review is still owed."

Sections (lines 22 to 26), from "The Build Review section" replaced:

```markdown
The Build Review section holds the review session's run of the code-review skill's Self-Review: its findings in the shape below, then its checks table, open questions and pre-existing defects. It links the test-coverage file the same session writes, which stays a file of its own.
```

New h2 after Sections:

```markdown
## Build Notes

The builder's handover, an h2 above Build Review in `3-build/review.md`. It opens with one line: the date, the base commit the build started from, and the gate command that passed. The base is what the review diffs from, since a build on the main branch has no branch to diff.

Then one bullet per departure from the design: what the code does instead, and why. A build that followed the design says "No departures." The review session reads them before the code and never edits them.
```

## references/artifacts-directory.md

The 3-build tree (lines 38 to 42), replaced:

```text
└── 3-build/
    ├── 1-prompt.md               # Complex features only
    ├── 2-review-prompt.md        # Starts the build's review session
    ├── 3-test-coverage.md        # Written by the build's review session
    ├── 4-pr-description.md
    └── 5-review.md               # Build Notes, then the Build Review
```

Line 45, last sentence replaced: "At the build's handover its stage holds its prompts and `review.md` carrying the Build Notes. The test coverage joins at the review and the PR description later, each renumbering the files after it."

## references/review-prompt.md

Line 3, first sentence replaced: "The prompt the requirements and design reviews hand their reviewer subagent. A build's review runs in a session of its own, started per [3-build/review-prompt-format.md](3-build/review-prompt-format.md)." The stage placeholder keeps its two values.

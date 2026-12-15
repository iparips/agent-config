---
created: 2026-12-15
updated: 2026-12-15
---

# sdd Edits: Routing

The size scale, the sizing stop, and the index value. Each edit replaces the named text whole. Lines are as read on 2026-12-15 at f7382cc, before the build side's edit; past line 35, SKILL.md's sit one lower once it lands. These edits keep SKILL.md at 120 lines.

## references/feature-size.md (new)

```markdown
# Feature Size

One scale, read at two thresholds. A package is the unit a repo builds and releases on its own; in a repo of skills, one skill. Any doubt rounds up: a doubtful small is simple, a doubtful simple is complex.

| Test                               | Simple                               | Small                                                              |
|------------------------------------|--------------------------------------|--------------------------------------------------------------------|
| Open decisions                     | None blocking                        | None at all, and the requirements leave no choice of how           |
| Packages the change touches        | One                                  | One                                                                |
| Interfaces that change             | None between packages                | None inside the package either: no new file, type, method or input |
| External API or platform behaviour | Only what the code already exercises | Only what the code already exercises                               |

A feature that fails a Simple test is complex. Every small feature is also simple.

What each size changes:

- Complex: each stage hands over to a fresh session, per ../SKILL.md § Rules.
- Simple: the stages run in one session, all but the build's review.
- Small: as simple, and the design adds nothing a builder needs, since there is no interface to state and no choice to make. Sizing suggests skipping it and its review, never the build's review.
```

## SKILL.md, glossary

Simple feature (line 30), replaced:

```markdown
- Simple and small feature - two sizes on one scale, [references/feature-size.md](references/feature-size.md). A simple feature's stages run in a single session, all but its build review, pausing only for the user's decisions; a small feature's do too, and skip the design on the user's yes.
```

## SKILL.md, workflows

Build triggers (line 84): "or a simple feature's design once its review says ready" becomes "a simple feature's design once its review says ready, or a small feature's requirements once theirs does and the user has agreed to skip the design".

Write Implementation Prompt (line 96): "Where the spec has no design doc yet" becomes "Where the spec has no design doc and its index does not mark the design skipped".

## SKILL.md, Rules

Line 112, replaced:

```markdown
- [references/decisions-file-format.md](references/decisions-file-format.md) owns what an unanswered decision becomes. Two further stops are allowed: a small feature's suggestion to skip its design, which waits for a yes, and the findings a stage's review parks, each written as a blocking decision.
```

## references/1-requirements/workflow.md

Step 6 (line 12), replaced:

```markdown
6. Size the feature on [../feature-size.md](../feature-size.md), and say which size and why in one line. Small: that line suggests skipping the design and its review, with the reason, and the workflow waits for the user's answer, the stop ../../SKILL.md § Rules allows.
```

Step 8 (line 14), replaced:

```markdown
8. Route on the size the review's fixes left. Small, with the user's yes: mark the Design row `skipped` in `index.md`, per [../review-notes-format.md](../review-notes-format.md), and run Build in this session. Simple, or small with a no: go straight on to Write Design in this session. Complex, or a request for the design prompt alone, whatever the size: hand over per Rules, writing `2-design/prompt.md` per [../2-design/prompt-format.md](../2-design/prompt-format.md).
```

## references/review-notes-format.md, index

After line 58's paragraph, add:

```markdown
A design the user agreed to skip reads `skipped` under Reviewed, with the reason under Findings, so it never reads as owed. No other stage is skipped.
```

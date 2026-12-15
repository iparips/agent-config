---
created: 2026-12-15
updated: 2026-12-15
---

# sdd Edits: Build Side

What a build follows where the design was skipped, its notes, and where its review parks a finding. Each edit replaces the named text whole. Lines are as read on 2026-12-15 at f7382cc. SKILL.md is 119 lines, and this side takes it to 120.

## SKILL.md, glossary

After Spec root (line 35), add:

```markdown
- Build spec - what a build follows and its review checks it against: the design, or the requirements and acceptance criteria where the user agreed to skip the design. Its decisions file is that stage's.
```

## references/3-build/build-workflow.md

Opening paragraph (line 3), replaced:

```markdown
The steps of ../../SKILL.md § Build: the code the build spec specifies, one green commit at a time, ending at a handover to a review session. The build prompt, where there is one, gives the reading order and the claims to verify; a simple feature has none, and reads its build spec in build order. This file gives everything that holds for every build.
```

Step 2 (line 6), first sentence replaced; the rest stands:

```markdown
2. Follow the build spec's order, one commit per step. That is the design's build order or, where the design was skipped, the requirements' In Scope list from top to bottom, folding bullets that cannot pass the gate alone into one commit.
```

Step 3 (line 7): "fix it in the spec's own design files" becomes "fix it in the build spec's files". Its third sentence, replaced:

```markdown
A choice the design never made goes to `2-design/decisions.md` per [../decisions-file-format.md](../decisions-file-format.md); where the design was skipped, step 4 holds instead.
```

New step 4, after step 3; steps 4 to 7 become 5 to 8:

```markdown
4. Where the design was skipped, a choice the requirements did not settle, or a change spreading past one package, means the feature has outgrown small. Stop, say so, set the index's Design row back to no, and run Write Design from its first step; its build order starts after the commits already made.
```

## references/decisions-file-format.md

Location, line 11: "decisions and assumptions about what is being built" becomes "decisions and assumptions about what is being built, and a build's parked review findings where the design was skipped".

## references/3-build/build-prompt-format.md

Line 5: "every decision in both decisions files" becomes "every decision in the spec's decisions files". Line 22: "the design file that owns it, and the reading order" becomes "the build spec file that owns it. The reading order", keeping each sentence within 35 words.

## references/review-workflow.md

Step 2 (line 9), last sentence: "or a build's `2-design/decisions.md`" becomes "or, for a build, its build spec's decisions file".

## references/3-build/review-prompt-format.md

In the block (line 14): "a parked finding's decision in 2-design/decisions.md, and the code fixes" becomes "and the code fixes", and a sentence follows the list: "You may also write a parked finding's decision in the build spec's decisions file."

## references/review-notes-format.md, Build Notes

Line 21, replaced:

```markdown
Then one bullet per departure from the build spec: what the code does instead, and why. A build that followed it says "No departures." The review session passes them to `<build_reviewer>` as the author's notes, and reads them before the code.
```

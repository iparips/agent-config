---
created: 2026-12-15
updated: 2026-12-15
---

# Review

## Build Notes

2026-12-15. Base commit e249654. No gate declared: each step passed the hand-run check its Build Order step names, and step 4's paper runs all held against the edited text.

- Four sentences the design specified ran past the text-generation skill's 35-word cap, so each was split with its meaning kept: build-workflow.md step 2, the Build triggers in SKILL.md, build-prompt-format.md line 22, and review-prompt-format.md's block. 3-sdd-build-text.md and 4-sdd-routing-text.md now carry the split text.
- Sentences over 35 words that the change only touched in passing were left as they were: code-review's Author's notes glossary entry, which kept its word count, and decisions-file-format.md's lines 48 and 92, which the change did not edit.

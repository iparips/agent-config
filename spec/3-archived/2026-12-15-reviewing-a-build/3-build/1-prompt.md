---
created: 2026-12-15
updated: 2026-12-15
---

# Build Prompt: Reviewing A Build

Starts the build stage in a fresh session. Pass this file to new-agent-tab.

```text
Build the change specified in spec/2-active/2026-12-15-reviewing-a-build: edits to the sdd and code-review skills in this repo, and to obsidian-tyto's AGENTS.md in the repo beside it.

Read index.md, then 2-design/2-design.md and 7-decisions.md up front. Read each text file only at the build step that pastes it: 5-code-review-text.md at step 1; 3-review-prompt-format.md and 4-sdd-text.md at step 2; 6-obsidian-tyto-text.md at step 3.

Conventions: this repo's AGENTS.md, and the manage-skill skill before editing anything under skills/. Load the text-generation skill before the first edit; every edited file is markdown.

Verify before trusting, as read on 2026-12-15: the line numbers in 2-design/2-design.md's References. Each edit names its text, so find the text when a line has moved.

The acceptance criteria need an obsidian-tyto build begun after this ships; do not run them. The hand-run checks under each build step are this build's gate.

If the spec is wrong, fix it in this spec's files and say so, rather than building around it.

Your last act: once every hand-run check passes, write the Build Notes section of 3-build/review.md, per the review notes format as 4-sdd-text.md amends it. Its base commit is HEAD as you start: record it before the first edit. Commit the spec folder alone, then start the review session with new-agent-tab on 3-build/2-review-prompt.md, titled "Build Review - reviewing a build". Run no self-review, and change nothing after the handover.
```

---
created: 2026-12-15
updated: 2026-12-15
---

# Build Review Prompt

Starts the build's review session; the build's handover passes this file to `new-agent-tab`.

```text
Review the build of the spec in spec/2-active/2026-12-15c-trimming-the-sdd-route. You did not write this code: read it cold, against the spec.

Load the sdd skill and run its Review A Stage workflow for the build. The build reviewer the skill resolves owns the checks; Review A Stage owns verifying, fixing and recording what they find.

You may write the Build Review section of 3-build/review.md, 3-build/test-coverage.md, the Build row and file links in index.md, a parked finding's decision in 2-design/decisions.md, and the code fixes for findings you judge real. Leave the Build Notes section as the builder wrote it, and every other file as you found it.
```

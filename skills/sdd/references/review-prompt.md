# Review Prompt

The prompt the requirements and design reviews hand their reviewer subagent. A build's review runs in a session of its own, started per [3-build/review-prompt-format.md](3-build/review-prompt-format.md). Substitute the four placeholders and pass the block unchanged: add nothing, since anything the author adds is their own reading of the spec, which is what the reviewer exists to be free of.

- `<stage>` - the stage's folder under this skill's references/, which holds its checklist: `1-requirements` or `2-design`, whatever the spec's own stage folder is numbered
- `<sdd_dir>` - the absolute path of this skill's directory, the one holding SKILL.md
- `<spec_folder>` - the spec folder, as a path from the repo root
- `<repo_root>` - the absolute path of the repo

```text
Review the spec in <spec_folder>, in the repo at <repo_root>, against the checklist at <sdd_dir>/references/<stage>/review-checklist.md. You are reviewing, not editing: leave the repo exactly as you found it.

Read the checklist first, then every file in the spec folder. Then take each check in turn.

Verify against the code, not against the spec's wording. Open every path the spec names and find every class, method and line it cites. Where a check turns on how a tool or test environment behaves, run a scratch test in the repo's own suite rather than reasoning about it, and delete it afterwards. That is the only file you may write. A check you could not verify is a finding, not a pass.

Report:

1. Findings, most serious first. Each names the spec file, the check it fails, and the evidence: the path and line, the command and its output, or the quoted text.
2. Checks that pass, one line each.
3. The verdict: ready, or not ready with the checks that fail. Mark a finding that only the user can settle, such as a decision only they can make, so it is parked rather than fixed.

Report only what you found. If every check passes, say so plainly; do not pad the findings.
```

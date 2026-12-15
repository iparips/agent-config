---
created: 2026-12-15
updated: 2026-12-15
---

# Build Prompt

Starts the session that edits the sdd skill to this spec. The spec has no design stage: the findings are already file, line and fix.

```text
Apply the fixes specified in spec/2-active/2026-12-15b-tightening-the-sdd-skill to the sdd skill in this repo.

There is no design. The spec is the 1-requirements folder, and where the Build workflow says "the design", read "the findings files".

Read up front: index.md, 1-requirements.md, then 7-decisions.md in full, since four findings' fixes rest on D1 to D6, and 8-review.md. Read each findings file immediately before the commit that applies it, and 5-walkthrough.md when a fix needs the run it belongs to.

Build order, one commit each:
1. 2-findings-works.md, F1 to F13.
2. 3-findings-duplication.md, F14 to F22.
3. 4-findings-clarity.md, F24 to F28 and F30 to F34.
4. Last, because they shift every line number: F23 and F29, and the layout move of D6.

Conventions: AGENTS.md in this repo. Load the manage-skill skill and follow its Update an Existing Skill workflow, and the text-generation skill before editing any file.

Verify before trusting:
- Line numbers are as of commit a761062, and f5a7953 for decisions-file-format.md. Run git diff against those commits for skills/ first. After your own first commit, find each rule by its quoted text.
- F2 and F9 describe the code-review skill's Self-Review contract and the Git section of AGENTS.global.md. Re-read both before editing around them.
- This repo's AGENTS.md has no Review Tooling heading, so it names no gate. Per commit, check instead that every relative link under skills/sdd resolves and no file there passes 120 lines.

The skill you are editing is live in this session. Read the Build workflow and Review A Stage once, now, and work from that reading, not from the file as you change it.

Commits are authorised: D2 says the build and its review session both commit.

The checks in 6-acceptance-criteria.md need fresh sessions, so leave all five for the user and say so in your report.

Load the sdd skill and run its Build workflow, which owns the guidelines to load, the commit discipline, fixing a wrong spec, and the handover to the review session.
```

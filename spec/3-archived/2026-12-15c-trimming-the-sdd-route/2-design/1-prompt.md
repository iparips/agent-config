---
created: 2026-12-15
updated: 2026-12-15
---

# Design Prompt

Starts the design session for trimming the sdd route. Paste the block into a fresh session, or pass this file to `new-agent-tab`.

```text
Design the spec in spec/2-active/2026-12-15c-trimming-the-sdd-route. This is design only: write the spec's design files and change nothing under skills/ or anywhere else in the repo.

Read in this order:
1. index.md
2. 1-requirements/1-requirements.md
3. 1-requirements/3-decisions.md - D1 and D2 are settled; design them, do not reopen them
4. 1-requirements/2-acceptance-criteria.md
5. 1-requirements/4-review.md - why the References name every site that assumes a design

The change: after a small feature's acceptance criteria, the model suggests skipping the design and waits for a yes. A build with no design then works from the requirements, and its review still runs.

Load the sdd skill and run its Write Design workflow, which ends the stage with its review and the build handover. Repo conventions: AGENTS.md and README.md. These skills are prose, not code: in design-format.md, drop the New Interfaces and Logging sections, and read "unit tests" as the acceptance criteria plus a paper run of each changed workflow.

Verify before trusting, read 2026-12-15 at e713661, since the tightening spec rewrote the same files:
- 1-requirements/workflow.md step 5 writes the acceptance criteria and step 6 sizes the feature
- build-workflow.md's opening paragraph and steps 2, 3 and 5 assume a design
- code-review's SKILL.md lines 78 and 87, and self-review-template.md lines 3, 43, 51 and 62, treat the design doc as the spec
- SKILL.md's Rules allow one decisions stop per stage plus one for parked findings

The decision with teeth: what a build reads in place of a design. The design has to give a design-less build its order, its Build Notes and its review's spec, each in the file that owns it today, without forking every workflow into two paths.

Secondary: one size scale shared by the glossary's simple-feature test and the new small-feature test, and a "skipped" value in the index status table.

Where the spec is wrong, fix it in the spec and say so in the report. Do not design around it.
```

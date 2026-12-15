---
created: 2026-12-15
updated: 2026-12-15
---

# Review

## Design Review

2026-12-15. The reviewer said not ready. Ready: all eight findings fixed in the spec.

### Des-1: The paper runs misread the size scale [fixed]

6-unit-tests.md called a two-skill change "simple", but two packages fail feature-size.md's Simple column, so it is complex. The routing text's step 8 also never said where a feature goes when the review's fixes take it past small.

Fixed: step 8 now routes on the size the review's fixes left, and the paper runs read a two-skill request as complex and a fix that opens a choice as simple.

### Des-2: The Build paper run used stale step numbers [fixed]

3-sdd-build-text.md inserts a step 4 in build-workflow.md, so Build Notes become step 6, but the run still said step 5.

Fixed: the run names steps 6 and 7.

### Des-3: The code-review build check missed the template [fixed]

2-design.md's step 1 check ran grep -n on a directory, which reads no file under references/.

Fixed: grep -rn.

### Des-4: The build order said to commit only when asked [fixed]

build-workflow.md step 2 commits each step, and the user's instructions let an sdd build do so.

Fixed: each build step is one commit, per the Build workflow.

### Des-5: Two docs the change makes stale had no replacement text [fixed]

decisions-file-format.md line 11 gives 1-requirements/decisions.md only what is being built, yet D5 parks a design-less build's findings there. build-prompt-format.md lines 5 and 22 assume two decisions files and a design file.

Fixed: 3-sdd-build-text.md carries an edit for each, and the build order and References name them.

### Des-6: A checkable assumption stayed in the requirements' decisions [fixed]

"The tightening spec is built first" holds: its build was reviewed at e713661.

Fixed: removed from 1-requirements/3-decisions.md, and the index's description of it updated.

### Des-7: The new Small bullet ran to three sentences [fixed]

4-sdd-routing-text.md's feature-size.md text broke the two-sentence bullet rule its own build order checks.

Fixed: two sentences.

### Des-8: A Behaviour Change row was mis-padded [fixed]

The "spreads past one package" row in 2-design.md broke the column alignment.

Fixed: the table re-padded.

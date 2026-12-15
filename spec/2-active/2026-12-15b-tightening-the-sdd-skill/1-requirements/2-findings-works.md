---
created: 2026-12-15
updated: 2026-12-15
---

# Findings: Works

Gaps, contradictions and dead ends from the two runs in [5-walkthrough.md](5-walkthrough.md), most serious first. Paths are under skills/sdd/, lines at commit a761062.

### F1: An open non-blocking decision has three fates

- Where: SKILL.md:84, references/decisions-file-format.md:58 and :64, references/1-requirements/review-checklist.md:9, references/2-design/review-checklist.md:9, references/2-design/prompt-format.md:25-27, :36 and :47-48, references/3-build/build-prompt-format.md:13, references/3-build/build-workflow.md:7
- Evidence: Rules say "A non-blocking decision left unanswered takes the recommendation, recorded as taken by default", so none stays open past the stage's stop. The requirements checklist says "An open non-blocking decision is fine, since the design closes it", and the design prompt hands the agent "the open one whose answer shapes the design most". The build prompt says "Non-blocking decisions are fine to hand over".
- Fix: per D1, an unanswered non-blocking decision stays open while the user talks the decisions through and takes its recommendation when they say to go on. Rules and decisions-file-format.md say so, and the open half comes out of both checklists and both prompt formats. A non-blocking decision raised during the build is written to the decisions file, takes its recommendation, and is flagged in the build's closing report: D5.

### F2: The build's commits break the global git rule, and the review's fixes have no rule

- Where: references/3-build/build-workflow.md:6, SKILL.md:117-125, AGENTS.global.md Git section
- Evidence: the build makes "one commit per step". The global rule says "the sdd skill commits a finished spec folder, and nothing else". Review A Stage fixes code and writes `review.md`, the test coverage and the index, and no step says to commit any of it or leave it.
- Fix: per D2, widen the global exception to the build's commits and the review session's, and add one step to Review A Stage committing its fixes and spec files.

### F3: The requirements checklist asks for the Out of Scope the format forbids

- Where: references/1-requirements/review-checklist.md:12, references/1-requirements/requirements-format.md:15-20
- Evidence: the checklist wants "the things a reasonable designer would otherwise pull in. An unstated exclusion gets designed." The format says the section defaults to omitted, "only to kill a reading someone actually proposed", "Not to list everything the story is not".
- Fix: reword the check to the format's bar, a reading someone proposed that the file does not kill.

### F4: Six checks test what no format file asks the author for

- Where: references/2-design/review-checklist.md:11, :12, :17, :19; references/1-requirements/review-checklist.md:10 and :14
- Evidence: the design checks want each construction site named, each test file named, replacement text for stale docs, and the design prompt marked spent in the index. design-format.md, unit-tests-format.md and the workflows ask for none of them. The requirements checks test "each scenario", and requirements carry no scenarios: acceptance-criteria-format.md calls them checks.
- Fix: add each ask to the format file or workflow step that owns it, and say "each check in acceptance-criteria.md" for scenario.

### F5: Three files give two times for writing a simple feature's review prompt

- Where: SKILL.md:85, references/3-build/review-prompt-format.md:5, references/2-design/workflow.md:11
- Evidence: Rules say the simple session "writes at that moment", the build's handover. The format file says "once its build is green" and, in the next sentence, "Writing it before the build starts". The design workflow writes it before Build. A build started by "build the spec" in a later session finds no file under the third.
- Fix: build-workflow.md step 6 writes it where the spec has none, and the other three statements go.

### F6: Two frontmatter triggers route to no workflow

- Where: SKILL.md:6-7, :10-11, :131, :141
- Evidence: "write a design prompt" and "hand this to a design session" are in the description and under no workflow; line 131 says Write Requirements owns the design prompt, whose Triggers omit both. "PR overview" is under Write PR Description and not in the description. "MUST load before writing any of the five" follows a list of six.
- Fix: add the two triggers to Write Requirements as entering at step 8 and writing the prompt whatever the feature's size, add "PR overview" to the description, and drop the count.

### F7: No step writes index.md

- Where: SKILL.md:74, references/1-requirements/workflow.md:7, references/review-notes-format.md:57-69
- Evidence: Rules say the index "carries the review status table" and the notes format says every stage gets a row "from the moment the spec is created". Step 1 only says "Pick the location", and the table's shape sits in a file first read at the review's step 5.
- Fix: make step 1 create the folder, its stage folders and `index.md` with the status table, linking review-notes-format.md.

### F8: The requirements stage prompt has no writer and no format

- Where: SKILL.md:39, references/artifacts-directory.md:26
- Evidence: "`1-requirements/prompt.md` exists only where the requirements were themselves handed to a session". No workflow step writes it and no format file describes it.
- Fix: delete it from both places until a workflow needs it.

### F9: The gate and the repo's review rules are read but not declared

- Where: references/3-build/build-workflow.md:5-6 and :9, SKILL.md:122, SKILL.md:50-58
- Evidence: the build reads the `code-review.review_rules` row and the Gate under `## Review Tooling`. Neither is in sdd's Preflight table, both belong to code-review, and no line says what a build does in a repo that names no Gate.
- Fix: declare both in Preflight as optional, with the no-gate default stated.

### F10: "review the build" in the builder's own session runs the review there

- Where: SKILL.md:113-119
- Evidence: the trigger is listed, and step 1 says "Build: run the `<build_reviewer>` workflow" whatever session reads it. Line 115 says "Its author never runs it".
- Fix: step 1 hands over per Rules where this session wrote the build.

### F11: The finding shape is read after the findings are written

- Where: SKILL.md:119 and :123, references/review-notes-format.md:19
- Evidence: step 1 runs the reviewer and step 5 first names review-notes-format.md. The default reviewer swaps to the file's shape only "where review_file already defines" one, and at that point the file holds Build Notes alone.
- Fix: step 1 reads review-notes-format.md before the reviewer runs.

### F12: A parked finding is a second stop in a stage that stops once

- Where: SKILL.md:84 and :125
- Evidence: "stop once per stage" against "the stage stops at the report ... until the user settles what is left". Nothing says whether a parked decision is blocking.
- Fix: line 84 names the review's parked findings as the one further stop, written as blocking.

### F13: Build assumes a prompt a simple feature never has

- Where: references/3-build/build-workflow.md:3, :5, :7
- Evidence: "The build prompt gives the reading order and the claims to verify", and step 1 reads "the repo conventions the prompt names". A simple feature has no `3-build/prompt.md`.
- Fix: say "where there is one", with the design's build order as the reading order otherwise.

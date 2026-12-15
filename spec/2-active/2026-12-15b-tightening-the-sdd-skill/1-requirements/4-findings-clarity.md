---
created: 2026-12-15
updated: 2026-12-15
---

# Findings: Clarity And Length

Undefined terms, readability and lines to cut. Paths are under skills/sdd/, lines at commit a761062, and decisions-file-format.md at f5a7953.

## Clear

### F23: decisions-file-format.md is 125 lines

- Evidence: the limit is 120, and this one was not known. Most of the file is hard-wrapped at 80 columns.
- Fix: unwrap it to one line per paragraph, which also brings it under the limit.

### F24: Three terms are used before any definition

- Evidence: Build Notes, SKILL.md:119, defined at review-notes-format.md:21. Gate, SKILL.md:85 and :122, defined at build-workflow.md:6. Blocking, SKILL.md:42, defined at decisions-file-format.md:57.
- Fix: one glossary line each, pointing at the owning file.

### F25: issues.fetch_command reads as one command and as a keyed row

- Evidence: SKILL.md:55 holds "the command that reads the tracker". 1-requirements/workflow.md:8 says "run the `fetch` command from `issues.fetch_command`", as if the row carried a `fetch=` pair.
- Fix: say "run `issues.fetch_command`" in the workflow.

### F26: The Preflight table brackets four variables and not three

- Evidence: SKILL.md:52-58 writes `<work_dir>` and `<code_guidelines>`, but `sdd.work_categories` bare. The code-review skill's table writes `code_guidelines` bare, and AGENTS.global.md rows are bare.
- Fix: bare names in the table, brackets only where a path or step substitutes the value.

### F27: Sub-specs have a layout and no workflow

- Evidence: SKILL.md:74 and :79 and artifacts-directory.md:71-88 lay them out. No step says when a spec splits, who writes a sub-spec's `index.md`, or which prompts it gets.
- Fix: add a short workflow, or a Rules line saying each sub-spec runs Write Design and Build as a spec of its own.

### F28: Two departures from the canonical structure

- Evidence: manage-skill puts Workflows before Rules; SKILL.md:72 and :89 reverse them. The three workflow files are 14, 11 and 11 lines, under manage-skill's 15-line bar for a reference file, though each line is a full paragraph.
- Fix: swap the two sections, and restate the bar in manage-skill as content, not lines.

### F29: Ten files break the text-generation skill's own limits

- Evidence: SKILL.md:74, :75 and :85 are bullets of 112, 105 and 139 words, against 100 per paragraph and two sentences per bullet. Line 85 holds the handover order, the title rule, the last-act rule and the build's exception. Hard-wrapped against "One line per paragraph", in whole or in part: design-format.md, decisions-file-format.md, 2-design/prompt-format.md, requirements-format.md, acceptance-criteria-format.md, build-prompt-format.md, unit-tests-format.md, review-notes-format.md, pr-description-format.md.
- Fix: split each long bullet into one rule per bullet, and unwrap the nine files.

## Succinct

### F30: The prompt formats argue for decisions already made

- Evidence: 2-design/prompt-format.md:6-13 ("Two prompts because they are two handovers"), :57-59 and :67-69. build-prompt-format.md:6-9 ("A file rather than a section of the index, for two reasons") and :34-36. review-prompt-format.md:5 and :7.
- Fix: cut all seven passages; the structure lists carry the rule.

### F31: Three SKILL.md rationales outrun their rule

- Evidence: line 76, "shipping order is unknown ... a rename breaks every link and citation. Cite a spec by its name for the same reason." Line 86, "A spec must be scannable for a cold reader ... as list and read do." Line 115, "their context is full of the writing and anchored on what they meant".
- Fix: keep one clause of reason on each.

### F32: Three shared format files open by justifying themselves

- Evidence: acceptance-criteria-format.md:7-9 and :13-16, decisions-file-format.md:7-9, :76 and :120-125, review-notes-format.md:3-5.
- Fix: cut to the rule, keeping "An empty file is a real answer" at decisions-file-format.md:124.

### F33: Dependencies and Glossary restate Preflight and Rules

- Evidence: SKILL.md:26-27 repeat the Holds cells of lines 56-58. The Stage prompt entry at line 39 repeats which handover writes which prompt, which Rules line 85 owns.
- Fix: Dependencies names the three inputs in one line, and the glossary entry keeps its first sentence.

### F34: Two workflow steps end on a sentence the agent does not act on

- Evidence: 1-requirements/workflow.md:14, "The context that knows which decisions are open ... dies with it." 2-design/workflow.md:5, "a name invented here is the one the builder implements and the reviewer inherits."
- Fix: delete both.

## Kept On Purpose

The checklists' one-line reasons stay. The subagent reads nothing else, and each reason says what failure looks like.

---
created: 2026-12-15
updated: 2026-12-15
---

# Findings: Duplication

Rules with more than one home. Each quotes the copies and names the keeper. Paths are under skills/sdd/, lines at commit a761062.

### F14: Who reviews a stage is said in five places

- SKILL.md:43: "For requirements and design, a reviewer in a subagent reads the spec against the stage's checklist. For a build, a review session of its own runs `<build_reviewer>` and fixes what it finds; the builder runs no review."
- SKILL.md:115: "Requirements and design are read cold by a reviewer in a subagent, a build by a review session of its own, which Build's handover starts."
- references/3-build/build-workflow.md:10: "Run no review of your own: the review session reads the build cold."
- references/review-prompt.md:3: "A build's review runs in a session of its own".
- references/3-build/review-prompt-format.md:7: "The review session is reader and fixer at once".
- Keeper: Review A Stage, SKILL.md:115. The glossary entry shrinks to "the check that ends a stage; see Review A Stage", and the other three sentences go.

### F15: The handover's last act and session title are said twice and three times

- SKILL.md:85 and references/3-build/build-workflow.md:11, word for word: "The handover is this session's last act: change nothing in the checkout after it."
- Title, SKILL.md:85: "`Build Review - searching by date` for a build's review session". build-workflow.md:10: "titled `Build Review - <spec>`". review-prompt-format.md:3: "a fresh session titled `Build Review - <spec>`".
- Keeper: the Rules bullet. build-workflow.md step 6 keeps only what is its own, writing the review prompt where the spec has none (F5), and says "hand over per Rules" for the rest.

### F16: Three decisions rules each have two or three homes

- Default, SKILL.md:84: "A non-blocking decision left unanswered takes the recommendation, recorded as taken by default." decisions-file-format.md:64: "An open decision the user leaves unanswered resolves to it, with "Taken by default" in place of who made it."
- Numbering, SKILL.md:36: "D numbers run on across both files". decisions-file-format.md:18: "D numbers run on across both". 2-design/workflow.md:7: "numbering on from the last requirements decision".
- Questions, SKILL.md:36: "Replaces the Questions section in each artefact." decisions-file-format.md:7: "The file replaces the Questions section in both."
- Keeper: decisions-file-format.md for all three. The Rules bullet keeps only the stop and where answers are recorded.

### F17: The design's split exception is said three times

- SKILL.md:81: "never becomes a folder repeating the stage's name (`2-design/design/`). Its topic files sit in the stage folder itself".
- 2-design/workflow.md:6: "splits into topic files in `2-design/` itself ... Never a `2-design/design/` folder".
- artifacts-directory.md:69: "has no `design/` folder: a folder named after its own stage repeats it. Its topic files sit in the stage folder".
- Keeper: artifacts-directory.md, beside the tree that shows it. The other two point at it.

### F18: Creating the stage folders is said twice

- SKILL.md:74: "Create all three stage folders with the spec, or the requirements and sub-specs folders where it has sub-specs ... never at the top level to be moved later."
- artifacts-directory.md:48: "All three stage folders exist from the moment the spec is made, or the requirements and sub-specs folders where it has sub-specs, so a file is never written at the top level and moved later."
- Keeper: artifacts-directory.md, which Rules already say "owns the tree".

### F19: Build Notes are specified twice and protected three times

- Content, build-workflow.md:9: "the base commit, the gate that passed, and each departure from the design with its reason". review-notes-format.md:23-25 says the same at length.
- Protection, SKILL.md:123: "Leave a build's Build Notes as the builder wrote them." review-notes-format.md:25: "and never edits them". review-prompt-format.md:18: "Leave the Build Notes section as the builder wrote it".
- Keeper: review-notes-format.md for content, the review prompt's block for protection, since it is the session's allow-list.

### F20: Write Implementation Prompt's steps restate the format file

- SKILL.md:135: "what to read up front, and what to defer to the commit that needs it." build-prompt-format.md:25-26: "which artefacts to read up front, and which to read immediately before the commit that needs them."
- SKILL.md:137: "Cut anything the spec already says." build-prompt-format.md:38: "Cut anything the spec already says." 2-design/prompt-format.md:44: "cut anything the spec already says".
- Keeper: build-prompt-format.md. The workflow keeps its Triggers, the write line, and step 2's re-check, which is the only step the format lacks.

### F21: Acceptance criteria's one home is announced in four files

- SKILL.md:38: "the only home for acceptance criteria."
- acceptance-criteria-format.md:7: "It is the only home for acceptance criteria."
- design-format.md:15-16: "the checks a person runs by hand live in `1-requirements/acceptance-criteria.md`."
- unit-tests-format.md:4: "The checks a person runs by hand live in `1-requirements/acceptance-criteria.md`".
- Keeper: acceptance-criteria-format.md. The two design files drop the sentence.

### F22: Three borrowed rules are restated

- unit-tests-format.md:49 and :55 name "120 lines", the text-generation skill's number. Say "the file limit".
- design-format.md:27: "Pad cells so columns align in the source." The text-generation skill owns table padding.
- design-format.md:33-34: "Load the mermaid skill before drawing; it owns every styling and syntax rule." SKILL.md:87 already says "the mermaid skill owns their syntax".
- Keeper: the owner skill in each case; delete the copies.

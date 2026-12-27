# Write Design

The steps of ../../SKILL.md § Write Design. Read first: [design-format.md](design-format.md), [unit-tests-format.md](unit-tests-format.md) and [../decisions-file-format.md](../decisions-file-format.md).

1. Load `<code_guidelines>`, where set, before naming any class, method or constant the design introduces, and its language reference for the target repo. The New interfaces section states signatures, so the design picks the building block and the name. Grep the repo for the shape each new type resembles and take that name.
2. Write `2-design/design.md`. A design past the text-generation skill's file limit splits into topic files per [../artifacts-directory.md](../artifacts-directory.md) § A Split File. Where the change alters what a screen shows, draw its wireframes per [wireframes-format.md](wireframes-format.md).
3. Write the design's open decisions and assumptions to `2-design/decisions.md`, and stop for answers as in Write Requirements. A design that tables options without choosing one has an open decision, and a fresh session cannot start on it.
4. Revisit `1-requirements/acceptance-criteria.md`, per [../1-requirements/acceptance-criteria-format.md](../1-requirements/acceptance-criteria-format.md). A check the design's unit-test plan now covers comes out, since the file holds only what a person must run by hand.
5. Bring `index.md` up to date: link every file the stage wrote, and mark `2-design/prompt.md` as spent where the spec has one.
6. Run Review Design.
7. Size a simple feature again, since the design now shows which packages and interfaces change. A complex one stays complex.
8. Simple: run Build in this session. Complex, or a request for the build prompts alone: write `3-build/prompt.md` per [../3-build/build-prompt-format.md](../3-build/build-prompt-format.md) and `3-build/review-prompt.md` per [../3-build/review-prompt-format.md](../3-build/review-prompt-format.md), then hand over per ../../SKILL.md § Rules. Re-check the spec's claims about code before naming which to verify: a claim you can confirm now is not worth the agent's time; one that rests on a signature or a construction site is.

---
created: 2026-12-15
updated: 2026-12-15
---

# Review Notes

## Build Notes

2026-12-15. Base commit 7f23fdf, with the build in the four commits 4c8a2a7 to 3f05a08. The repo declares no gate: the check the build prompt names, every relative link under skills/sdd resolving and no file there past 120 lines, passes at 3f05a08.

- The check failed on the first three commits for skills/sdd/SKILL.md and decisions-file-format.md alone. Both were over 120 lines before the build, and the prompt's order fixes them last.
- Review A Stage's steps moved out of SKILL.md into skills/sdd/references/review-workflow.md. The layout move of D6 left SKILL.md at 134 lines, not within the limit as the requirements said: D7 in 2-design/decisions.md, taken by default.
- SKILL.md's frontmatter description is unwrapped to one line, and Write Implementation Prompt's last two paragraphs are one. F29 names neither, and both were needed to reach 120.
- The unwrap of F29 also joins the prose inside `markdown` fences, since those examples model what an artefact looks like. Other fences are untouched, and a word diff of the unwrap is empty.
- F9's no-gate default is the builder's wording, since the finding states none: say so once, run the check the build prompt names where it names one, and write `no gate declared` in the Build Notes.
- F1 also rewords decisions-file-format.md's "A decision a builder can defer is open", which is outside the finding's Where list and says an open decision reaches the build.
- F4 also changes "unless a scenario compares against them" in requirements-format.md to name an acceptance check. It is the same wrong word the finding fixes in the checklist.
- F6's two triggers hand over per Rules, so they commit the spec folder and start the design session as well as writing the prompt. The finding says only that they write it.
- F2's new step has the review session make one commit, as D2's scenario counts it.
- F8 renumbers the requirements stage in the example tree, since its prompt was file 1.
- F28 changes three lines of skills/manage-skill/SKILL.md, not one: the glossary and the audit step both restated the 15-line bar.
- F30 cuts all of 2-design/prompt-format.md lines 6 to 13, including "Keep the file rather than deleting it". The design workflow's new step 5 marks the prompt spent in the index, which says as much.
- The layout rules in artifacts-directory.md sit under five h2 headings, with the naming rules under a label line, so that file stays short of the six that would need a table of contents.
- Neither `code_guidelines` nor `unit_test_guidelines` was loaded. The build writes no code, and the prompt names the manage-skill and text-generation skills in their place.
- Commit 7f23fdf is another session's, made in this checkout after the build prompt was written. It touches the trimming spec alone.

## Build Review

2026-12-15. Reviewer's verdict: ready, with two findings. Now: ready, both fixed. Coverage: [3-test-coverage.md](3-test-coverage.md).

### Build-1: A simple build's handover no longer says to commit and start the review session [fixed]

F15 cut build-workflow.md step 6 to "hand over per ../../SKILL.md § Rules". The Rules bullet that commits the spec folder and starts the session opens "Handing over a complex feature's stage", and the build bullet named only the prompt file, so a simple build had no step committing its Build Notes or starting the review.

Fixed: skills/sdd/SKILL.md's build handover bullet now says the build commits the spec folder alone and starts the review session on `3-build/review-prompt.md`.

### Build-2: build-workflow.md restates the build's decision default [fixed]

skills/sdd/references/3-build/build-workflow.md step 3 said a non-blocking decision "takes its recommendation, recorded as taken by default", the D5 rule decisions-file-format.md:54 now owns. F16 names that file the one home for the default.

Fixed: step 3 says a non-blocking one does not stop the build, per that file.

### Checks

| Check             | Result                                                                                                                                       |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Design delta      | Pass. Each of F1 to F34, D1 to D7 traced to its edit; the Build Notes' departures all hold their reasons                                     |
| Unrequested edits | Pass. The extras the Build Notes list each serve a named finding                                                                             |
| New branch tests  | Not applicable: no code. The five hand checks stand in, per the coverage file                                                                |
| Leftovers         | Pass. No TODOs, local paths or session links in the diff                                                                                     |
| Rules             | code_guidelines and unit_test_guidelines not applied: the diff is skill prose. Checked against text-generation and manage-skill instead: pass |
| Suppressions      | Not applicable: the repo declares no review rules                                                                                            |
| Line moves        | Pass. Moving Review A Stage's steps out is D7 and manage-skill allows it; the unwraps follow "One line per paragraph"                        |
| Gate              | Not applicable: no Review Tooling heading. The build prompt's check, links resolving and no file past 120 lines, passes after the fixes      |

### Open questions

- None.

### Pre-existing

- skills/sdd/SKILL.md's Decisions bullet in Rules runs to five sentences against the text-generation skill's two per bullet. Four predate the build; F12 required the fifth. Fixed after the review: split into two bullets.
- Several unwrapped bullets in the format files run past two sentences, since the unwrap kept their content. Fixed after the review, bar numbered workflow steps of three sentences.

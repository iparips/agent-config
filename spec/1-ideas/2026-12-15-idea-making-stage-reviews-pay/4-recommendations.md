# Recommendations

Ranked by expected effect. Each names the sdd file it changes.

## Cut The Noise

1. Spec lint script, run by the author before the review. It checks file length, that the index and the folder agree, that links resolve, that every resolved marker carries a date, and that each file:line exists. The reviewer gets its output and skips those checks. Removes about 25 findings in 204. Change: a script in skills/sdd, and the Review A Stage workflow in SKILL.md.
2. Stop linking files before they exist. The index gains review.md and the next stage's prompt when each is written, and the checklist says so. Removes a finding from most design reviews. Change: review-notes-format.md, artifacts-directory.md, 2-design/review-checklist.md.
3. Cite by symbol, not by line. A spec names file and method; a line number only where the method is ambiguous. Give counts only where a decision turns on them. The reviewer flags drift only where it would send the builder wrong or change a decision. Removes about 20 findings. Change: requirements-format.md, design-format.md, both checklists.
4. Record user directives as decisions. A sanctioned worktree or a parallel build becomes a resolved decision the reviewer can read. Report a check the environment blocked as unverified, apart from the findings. Change: decisions-file-format.md, review-prompt.md.

## Raise The Signal

5. Severity in the reviewer's report: blocker, gap or tidy. Not ready only on a blocker or a gap. Tidy findings are fixed and recorded as one line, not an h3 each. The verdict then means something. Change: review-prompt.md, review-notes-format.md.
6. An execution pass in the prompt. Before the checklist, the reviewer runs what the build will run, where the spec makes it possible: the bundle, lint over the files the design adds, the test environment, each tool flag the spec relies on. After the checklist, one open question: what would this build get wrong that no check asks about? Change: review-prompt.md.
7. Author-side tables for the two recurring gaps. The design carries a changed-method table (method, test heading, test file), built from New interfaces, and a docs table (name changed, doc hit by grep, replacement text). The reviewer compares tables rather than hunting. Change: design-format.md, unit-tests-format.md, 2-design/review-checklist.md.

## Cover What One Round Misses

8. A sibling check for sub-specs. Where siblings are active, the design review reads their interfaces and file lists for shared names and files. A parent-notes section collects each sub-spec's notes, and the parent session sweeps it before the next sub-spec starts. Change: 2-design/review-checklist.md, artifacts-directory.md, SKILL.md.
9. A delta review after a reshape. When a resolved decision rewrites In Scope or the interfaces after the review, the author starts a reviewer on the changed files alone. Change: Review A Stage step 4.
10. Record severity and escapes. Each review.md finding carries its tier, and a build finding traced to the spec is tagged as an escape. A later pass like this one becomes a grep. Change: review-notes-format.md, the code-review skill's Self-Review.

## Expected Effect

Recommendations 1 to 4 remove about 30% of findings, nearly all housekeeping, at no loss of value. Recommendations 5 to 7 redirect the reviewer's effort to execution, where the blockers come from. A round should then report fewer, larger findings, and a ready verdict becomes possible.

## Open Questions

- Measure the cost? Running the context-audit skill on one design-review session would give its token share, which this spec cannot.
- Record tidy findings at all, or only their count?
- Should the sibling check run in the parent session rather than each sub-spec's review, since only the parent may edit the root files?

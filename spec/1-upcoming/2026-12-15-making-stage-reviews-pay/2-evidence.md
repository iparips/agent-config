# Evidence

204 findings across 26 review rounds: 80 in 11 requirements rounds, 124 in 15 design rounds. Every round's verdict was not ready.

## Outcomes

| Outcome  | Count | Share |
|----------|-------|-------|
| Fixed    | 186   | 91%   |
| Parked   | 10    | 5%    |
| Rejected | 8     | 4%    |

Rejections: two files over 120 lines kept by choice (2026-12-10b Des-1, 2026-12-13 Des-1), two worktree findings the user had asked for (14b Req-16, sub-spec 5 Des-19), a tool run the reviewer's permissions blocked (2026-12-13 Des-2), a cloc recount (14b Req-23), an untestable assumption (2026-12-10c Req-7), and a Preact-loading claim a scratch run disproved (2026-12-15 Des-6).

## Findings By Kind

My classification from reading each finding. Boundaries are judgement, so treat the shares as rough.

| Tier         | Count | Share | What it means                                                                   |
|--------------|-------|-------|---------------------------------------------------------------------------------|
| Blocker      | ~44   | ~22%  | Build, lint, CI or shipped behaviour would fail, or the design would go wrong   |
| Gap          | ~98   | ~48%  | The builder would stall or guess: missing test heading, site, doc text, scope   |
| Housekeeping | ~62   | ~30%  | Index links, line and count drift, file length, decision wording, stale status  |

## Blockers Worth Naming

Each was found by running something, not by reading.

- 2026-12-10d Des-1: a field initialiser left read_note undefined in the bun bundle while tsc and vitest passed. A scratch bun build showed it.
- 2026-12-15b Des-1: bun --bun ran every tool under Bun, so Vitest coverage failed.
- 2026-12-15b Des-2: moving the code out of scripts/ raised 31 lint warnings, since the Obsidian plugin exempts that path.
- 2026-12-15b Req-3: a folder install symlinks, so scratch-repo checks would pass on Tyto's own copies.
- 2026-12-15c Req-2: claude -p loads local CLAUDE.md, hooks and skills that CI lacks.
- 2026-12-15c Des-3: a pure rename has no +++ line, so the diff parser dropped it.
- 2026-12-14 Des-1: the planned tests failed lint on no-undef and no-inner-html.
- 2026-12-14b Req-1: three concurrent sub-specs all had to edit the same wiring files.
- 2026-12-14b Req-10: a suppression comment for a rule the main lint does not run fails as unused.
- Sub-spec 4 Des-2: commit 8 broke typecheck through two imports by path.
- Sub-spec 5 Des-14: vi.advanceTimersByTime left the retry unsent; it needed the async form.

Two blockers sat outside the checklist: 2026-12-15c Des-9, a skipped file shown as clean, and Des-10, a missing judge status with no rule.

## Recurring Findings

| Finding                                           | Design reviews it appeared in |
|---------------------------------------------------|-------------------------------|
| Unit-test plan missing a heading for a method     | 10 of 13                      |
| Index lists a file not yet written, or omits one  | 9 of 13                       |
| Stale doc named but no replacement text           | 8 of 13                       |
| Checked assumption still listed                   | 8 of 13                       |
| Line number or count drifted                      | most                          |
| File over 120 lines                               | 4 of 13                       |

The index finding is self-inflicted: the design links review.md and the next prompt before the review that writes them has run. Six reviews record "Fixed: this file".

## What The Build Reviews Caught Later

Nine build reviews found five defects that trace back to the spec, none severe: a missed construction site (sub-spec 4 Build-4), an unnamed shared band order (2026-12-15 Build-2), a wrong prediction of moved tests (2026-12-10c Build-1), a missing seed-cases step (2026-12-10d Build-2) and stale counts (sub-spec 1 Build-2). The rest of the build findings are code shape: size limits and test gaps.

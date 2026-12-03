# Skill Comparison

Of the 22 generalisable rules, the code-generation skill covers 2, covers 9 in
part, contradicts 1 and misses 10. The skill's git history in agent-config
shows its naming, DDD and return-type sections landed on 2026-09-08, during
this cleanup, so the covered rules were written from this delta rather than
followed during it.

Rule numbers refer to [3-derived-rules.md](3-derived-rules.md). Skill sections
are those in SKILL.md at 2026-09-08 22:32, uncommitted edits included. Part
says where the rule belongs in the split proposed in
[5-skill-layout.md](5-skill-layout.md): Core is language-independent, TS is
the TypeScript reference.

## Rule by rule

| Rule | Part      | Skill status | Where, and what is missing                                                                 |
| ---- | --------- | ------------ | ------------------------------------------------------------------------------------------ |
| 1    | Core      | Partly       | Size limits says split a package by responsibility; nothing on models beside their readers |
| 2    | Core      | Misses       | No rule on what stays at a root, or on writing down a placement test                       |
| 3    | Core      | Partly       | Shorter Lifetime says not to thread a collaborator; silent on methods sharing a parameter  |
| 4    | Core      | Misses       | No signal for a shared prefix                                                              |
| 5    | Core      | Misses       | No signal for a dependency used by one method                                              |
| 6    | Core      | Partly       | Failures to watch for says a service with no verb does two things; no collaborator test    |
| 7    | Core      | Misses       | No rule on statics beside instance methods                                                 |
| 8    | Core      | Partly       | Shorter Lifetime makes the scope a class; nothing on private fields and exposed behaviour  |
| 9    | Core, TS  | Covers       | What a call returns; the this-is predicate mechanics are the TS part                       |
| 10   | Core      | Partly       | TypeScript data shapes bans literals; paired fields set by one factory is not stated       |
| 11   | Core      | Misses       | No rule on bundling a parameter list into a value                                          |
| 12   | Core      | Partly       | Naming says purpose over implementation; nothing on producer names or reader-named methods |
| 13   | Core      | Covers       | Failures to watch for, with the same examples                                              |
| 14   | Core      | Partly       | Reach for a better verb; but its example TurnStepService was itself split a day later      |
| 15   | Core      | Misses       | No rule on qualifying a generic word with its system                                       |
| 16   | Core      | Partly       | A what-comment signals a rename; nothing on a name covering one of three outputs           |
| 17   | Core      | Partly       | Split state by lifetime is there; record the input where it arrives is not                 |
| 18   | Core      | Misses       | No rule against a pass-through layer, or on a tool reporting for its owner to react        |
| 19   | Core      | Misses       | Comments section says why-only; nothing on verifying the why against the platform          |
| 20   | Core      | Misses       | No rule on keeping an ordered pair of calls in one method                                  |
| 21   | Core      | Contradicts  | A flat 120-line limit with no exemption; the rules file says 100, 15 and 7 instead         |
| 22   | Core      | Misses       | No rule on one word per concept                                                            |

Of the six repo-specific rules, 3, 4 and 6 are TypeScript or React mechanics
and go to the TS reference. Rules 1, 2 and 5 belong in docs/AGENTS.md, two
sections of which are now wrong: Package Layout still puts value objects in
models/, and architecture/7-package-design.md still counts engine as seven
root files.

## Recommended edits

Added rules, one line and one example each, all in the Core part

- Package layout: rules 1 and 2, under Size limits, replacing the bare "split by responsibility".
- Splitting a class: rules 3 to 7 as five signals in a new subsection, with the EditEngine (Engine) walk from spec 16 as a reference file.
- Shorter Lifetime workflow: rule 8, and the second half of rule 17.
- Naming a type: rules 12, 15 and 22. Naming, function level: rule 16.
- A new "Where a call lands" subsection: rules 18 and 20.
- Comments: rule 19, as "a why comment states a verified fact, or the guard is a hypothesis to probe first".
- Blocks and state: rules 10 and 11.
- Size limits: rule 21, plus a closing step that lists files and functions over the limit before the task ends.

Reworded rules

- Size limits: settled on the skill's numbers, 120 lines per file, 20 per function, 10 files per package. The rules file and docs/AGENTS.md now state the same.
- Naming a type: the three bullets on judging a name as a reader who has not opened the file say one thing; make them one bullet.
- Reach for a better verb: replace the TurnStepService example, which no longer exists, with "split first, as TurnStepService became ModelAsker and ToolCallExecutor; suffix only what is left".
- What a call returns: TurnStepResults is now TurnStepOutcomes (Engine).
- Shorter Lifetime: the rule named the factory TurnFactory; the code has TurnRunnerFactory. Settled: the factory is named for the scope object it builds, so the rule now reads TurnRunnerFactory.
- Comments and Portability: replace javadoc, @param and Foo.java with doc comment and a neutral path, so the Core part names no language.

Rules to move out of SKILL.md

- To the TS reference: the whole TypeScript data shapes section; the this-is narrowing mechanics from What a call returns; the defaulted-parameter detail for Adding Constructor Dependencies; repo rules 3, 4 and 6.
- To a gating reference: the two feature-gate workflows and the gate-key naming bullet. They apply to one class of repo and cost every load.
- To drop: Function shape, parse then execute then format. Nothing in 39 commits moved toward this shape, and runTurnStep (Engine) reads as guards then a delegate.

Structural change

SKILL.md is about 200 lines and 19KB, against the 120-line cap the
text-generation skill sets. Split it into a Core part holding every
language-independent principle and references that exist only where the
mechanics differ by language. The concrete layout, with headings, list forms,
limits and file split, is in [5-skill-layout.md](5-skill-layout.md).

## Present at the baseline, not followed

The rules below existed on 2026-09-07 in the skill's Aug 5 version, in
code_readability.md, or in docs/AGENTS.md.

- File and function limits: five files were over 120 lines, three functions ran 35 to 83 lines, and engine held 37 files against a cap of 10. A number with no checkpoint does not bite; the closing measurement step above is the fix, and the data-file exemption is what makes the number credible.
- Names describe purpose, not implementation: CommandEffect, SeenPaths, TurnBudget and noteSnapshot all passed that test for their writer. The abstract rule needed the concrete tests added on Sep 8, which then need to stay short enough to apply.
- AGENTS.md, a service never holds the state it operates on: NoteChoiceService (Engine) still holds NotesChosenByUserRepository, recorded as a deliberate bend in spec 15/4. Add "or say why in a comment" so a knowing exception is distinguishable from a miss.
- Name every factory method build, private helpers too: askersFor and dispatcherFor in TurnRunnerFactory (Engine) were edited in the cleanup and kept their names. The rename sweep in Completing a Rename should include locals and helpers typed as the renamed class; builders.ts still names a HarnessToolsService local harness.

Followed well, and worth keeping as written: renames as their own commits,
seven of the 39; appending TargetNoteResolver to the end of EditEngine's
constructor; and the rename sweep in 62627c3 that caught locals and test file
names.

# Design Review

Whether a spec's design is ready for a build session that gets the spec files and nothing else. Run before the implementation prompt is written.

Read by the reviewer the stage review in SKILL.md starts in a subagent.

## Checks

- Every decision in `3-decisions.md` is resolved or named non-blocking. A decision the design closed carries its answer, not only its options table.
- Every assumption checkable against the code has been checked, and the checked ones are gone from the file. What remains is either uncheckable before the build or a claim the prompt names to verify.
- New interfaces cover every type, method and constructor parameter the change adds, and say where each existing construction site gets the new argument. A construction site nobody named is where the build stalls.
- The unit-test plan has a heading for every production method the design changes, including an existing method that only gains a parameter, and names the test file each lands in. Check it method by method against the interfaces files, not by reading the plan for gaps.
- Every test helper or fake the plan relies on works in the suite's real environment: its runner, its DOM shim, its mocks. Run a throwaway test outside the repo where that is in doubt.
- Every file:line in the References still points at the code named. A line number that has drifted sends the builder to the wrong site.
- The build order is stated, in a tasks file or in the prompt, with each commit green on its own.
- Every doc the change makes stale, such as an architecture page, carries its replacement text in the design.
- The index lists every file in the folder, and each spent handover says it is spent.
- Every file sits within the text-generation skill's length limit.

## Verdict

Ready, or not ready with the failing checks. A design failing only on something the user must settle is reported and parked, not written around.

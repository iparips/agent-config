# Design Review

Whether a spec's design is ready for a build from the spec files and nothing else.

Read by the reviewer that ../review-workflow.md § Review Design starts in a subagent.

## Checks

- Every decision in both decisions files is resolved, and one the design closed carries its answer, not only its options. Each resolved one is marked `[resolved YYYY-MM-DD]`, never a bare `[resolved]`.
- Every assumption checkable against the code has been checked, and the checked ones are gone from the file. What remains cannot be checked before the build.
- New interfaces cover every type, method and constructor parameter the change adds, and say where each existing construction site gets the new argument. A construction site nobody named is where the build stalls.
- The unit-test plan has a heading for every production method the design changes, including an existing method that only gains a parameter, and names the test file each lands in. Check it method by method against the New interfaces section, or its file where that is broken out, not by reading the plan for gaps.
- Every test helper or fake the plan relies on works in the suite's real environment: its runner, its DOM shim, its mocks. Run a scratch test where that is in doubt.
- Every method mentioned, in any file, names its class: ScopeFiles.isInScope, never isInScope. Signatures on an existing class sit in a stub of that class, not under a bare file path.
- Every file:line in the References still points at the code named. A line number that has drifted sends the builder to the wrong site.
- A design that changes a screen has wireframes per [wireframes-format.md](wireframes-format.md): every view it alters is drawn, and each label, count and key matches the text.
- The build order is stated, in the design or in `tasks.md`, with each commit green on its own.
- Every doc the change makes stale, such as an architecture page, carries its replacement text in the design.
- Every file sits in its stage folder, none at the spec's top level but `index.md`.
- The index lists every file in the spec, and marks `2-design/prompt.md` as spent where the spec has one.
- Every file the stage wrote follows the text-generation skill: its sentence, paragraph and file length, its Formatting section, and its code-mention rules. A cold builder reads every line, so a breach costs every reader after it.

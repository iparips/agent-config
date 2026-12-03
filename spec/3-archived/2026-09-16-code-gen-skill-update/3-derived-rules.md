# Derived Rules

Twenty-two rules a new agent could follow from the first line, then six that
only fit this repo. Each names the finding it comes from in
[2-findings.md](2-findings.md).

## Generalisable

1. Fold a package by concept, and put each value object beside the service that reads it. (Finding 1)
   - (why) A models folder separates a type from its only reader, so neither explains the other.
   - Example: choice-request.ts sits in engine/tools beside NotePathsShortlistTool (Engine), which builds it.
2. Keep at the package root only what spans the sub-packages, and write down the placement test for the boundary two folders could claim. (Finding 1)
   - (why) A root file says it spans groups; an unstated test is re-argued at every new file.
   - Example: takes a ToolCall, returns a result, so NoteEditTool (Engine) is in tools/ and NoteEditor is not.
3. Move methods that all take the same object as a parameter onto a class built around that object. (Findings 2, 3)
   - (why) The parameter list is saying where the behaviour lives.
   - Example: seven of nine EditEngine (Engine) private methods took a Turn; the loop became ConversationTurnRunner.run.
4. Extract a class around methods that share a name prefix. (Finding 2)
   - (why) The prefix is a class name the code has not written yet.
   - Example: five conclude methods became TurnEndingService and TurnOutcomes (Engine).
5. Send a dependency used by one method into a class extracted around that method. (Finding 2)
   - (why) A collaborator held for one caller widens every other reader's view of the class.
   - Example: ChatProvider and HarnessTools left EditEngine with askModel, as ModelCaller (Engine).
6. Split a class whose collaborators serve disjoint sets of methods. (Finding 4)
   - (why) Each half then holds only what it uses, and the constructor says so.
   - Example: TurnStepService held five collaborators for two jobs, now ModelAsker and ToolCallExecutor (Engine).
7. Keep static builders and collaborator-holding methods in separate classes. (Finding 4)
   - (why) A caller should not have to know which spelling each method uses.
   - Example: TurnConclusionService split into TurnOutcomes, all static, and TurnEndingService (Engine).
8. Give a scope object its collaborators as private fields and expose behaviour, not the fields. (Finding 3)
   - (why) A bag of readonly collaborators invites callers to reach through it, and the compiler cannot stop them.
   - Example: turn.cancellation.cancel() became turnRunner.cancel() on ConversationTurnRunner (Engine).
9. Give a call with more than one non-trivial outcome a union of named states, a narrowing predicate and an exhaustive switch. (Finding 5)
   - (why) A wrapper around a nullable makes the reader reconstruct one fact from two layers.
   - Example: Attempt of ResolvedNote or null became TargetResolved, NoNoteBound and ResolutionFailed (Engine).
10. Build a result through named static factories that set paired fields together. (Finding 5)
    - (why) A literal lets one call site set the pair inconsistently.
    - Example: ToolCallOutcome.refused(reason) (Engine) sets result and refusal at once.
11. Bundle parameters that always travel together into a value class. (Finding 6)
    - (why) A five-argument signature is kept in order by every caller; a value is kept in order once.
    - Example: askModel's five parameters became ModelRequest (Engine).
12. Name a value for what it holds, not for who produced it, and name its methods for the reader of each. (Finding 6)
    - (why) A producer name says an effect occurred without saying which.
    - Example: CommandEffect became NoteOpenedByObsidianCommand (Commands), with descriptionForModel and descriptionForUser.
13. Give a mutable, consulted or spent thing a shape name, since a plain noun promises an immutable value. (Finding 7)
    - (why) Two instances with equal fields must be swappable for a plain noun to be honest.
    - Example: SeenPaths became PathsReturnedByVaultRepository; IterationBudget became IterationCounter (Engine).
14. Name a service with an agent noun; when none fits, split it before suffixing Service. (Findings 4, 7)
    - (why) A service that will not take a verb usually does two things.
    - Example: TurnIteration took the suffix as TurnStepService, then split into ModelAsker and ToolCallExecutor (Engine).
15. Qualify a generic domain word with its system once the type leaves its package. (Finding 8)
    - (why) Inside commands/ a command is obviously Obsidian's; in engine/ it could be anything.
    - Example: CommandRunner became ObsidianCommandRunner (Commands).
16. Name a method for every effect it has, and split a function named for one of the things it returns. (Finding 8)
    - (why) A reader trusts the name and skips the body.
    - Example: recordEdit became storeCursorPositionAndWrittenNote (Engine); noteSnapshot split into noteContext and dateAndSkills.
17. Build state inside the shortest scope that needs it, and record an input on the line after it arrives. (Finding 9)
    - (why) The scope is then a class a reader can open, and the input's fate is visible where the input is.
    - Example: TurnSpend (Engine) is built inside run; EditEngine.runTurn appends the utterance before building the runner.
18. Route a call to the class that holds what it needs, and let a tool report while its owner reacts. (Finding 11)
    - (why) A pass-through layer wraps an argument for the next layer to unwrap.
    - Example: ask_user moved from HarnessTools to ToolDispatcher (Engine); ObsidianCommandRanResult travels back for the dispatcher to act on.
19. Verify a claim about the platform before writing a guard on it, and prefer showing the fact to refusing the action. (Finding 11)
    - (why) A guard built on a hypothesis refuses cases the user asked for.
    - Example: three probes disproved the stale-editor claim; TurnStep.edited (Engine) now names the note instead.
20. Keep a call and the record or log that must follow it inside one method. (Finding 11)
    - (why) Two methods that must be called in order are a worse coupling than one parameter.
    - Example: the askModel and logPass split was reverted in ModelAsker (Engine).
21. Measure a function by its branches as well as its lines, and exempt declaration-only files from the file limit. (Finding 2)
    - (why) A 263-line schema file needs nothing; a 64-line switch with 16 cases does.
    - Example: tool-schemas.ts stays; PanelReducer.reduce (Session) is the candidate.
22. Use one word for one concept across the codebase. (Finding 8)
    - (why) Result and Outcome for the same idea makes a reader look for a difference that is not there.
    - Example: TurnStepResult became TurnStepOutcome (Engine) to match Outcome (Shared).

## Repo-specific

1. Engine has six concept folders: turn, tools, waiting, note-editing, note-binding, prompting. The root holds EditEngine, ToolDispatcher, EngineFactory, TurnProgressPublisher and TurnStep (Engine).
   - (why) Spec 15 settled the folders and the placement test.
2. Repository means state held across calls, and the package states the scope: everything under engine/turn dies with the turn, and a session-scoped Set lives in TurnRunnerFactory (Engine).
   - (why) The suffix carries neither scope nor whether the holder can supply what it was never given.
3. Write a tagged union of classes as a readonly kind field typed as const over an enum, read by a switch with no default. (Finding 5)
   - (why) A tool added without a branch then fails to compile.
   - Example: HarnessResultKind and the four classes in harness-results.ts (Engine).
4. A React component holds what it decides; subscriptions that only dispatch go into a hook that declares its own ports interface, which the props extend. (Finding 10)
   - Example: useEngineEvents and useTargetNote (Session).
5. Prefix anything about commands with Obsidian, and give a value read by the model and the panel a descriptionForModel and a descriptionForUser. (Findings 6, 8)
6. When appending a constructor dependency in TypeScript, insert it before the first defaulted parameter rather than at the end. (Finding 2)
   - Example: modelCaller and turnEnding sit before noteOpener in TurnRunnerFactory (Engine).

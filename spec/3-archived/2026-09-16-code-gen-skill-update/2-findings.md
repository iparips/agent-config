# Findings

Eleven kinds of change recur between 7d881d7 and ce12a69. Each entry gives
the shape before, the shape after, and the reason the specs or commits gave.

## 1. Package split by concept, not by kind

Before: engine held 24 files in its root and 13 in models/, one folder per kind
of thing. After: six folders named for a concept, with each value object beside
the service that reads it. choice-request.ts sits in tools/ beside the
shortlist tool that builds it; turn-budget.ts sits in turn/ beside the
repository owning its lifetime.

EditEngine, ToolDispatcher, EngineFactory, TurnProgressPublisher and TurnStep
(Engine) stayed at the root because they span the groups. The placement test
was written down: a tool takes a ToolCall; NoteEditor (Engine) takes an
EditOperation, so it is not one. Commit f7a9ae8, spec 15.

## 2. A controller split by responsibility, not by line count

Before: EditEngine (Engine) was 172 lines and 16 methods carrying five jobs.
After: 47 lines holding a queue, a factory, a publisher and a resolver. The line
count was a symptom. Commits a10cfff, cc23577; spec 16 and spec 17/5.

| Responsibility     | Signal in the old code                              | Became                       |
| ------------------ | --------------------------------------------------- | ---------------------------- |
| Single-flight      | A queue field and a three-line comment              | UtteranceQueue               |
| Prompt assembly    | Six of nine uses of two collaborators in one method | ModelCaller                  |
| Ending a turn      | Five methods sharing the conclude prefix            | TurnEndingService            |
| The loop itself    | Seven of nine private methods took a Turn parameter | ConversationTurnRunner.run   |
| Session binding    | The one method left not about running a turn        | Stayed, with the resolver    |

## 3. Behaviour moved into the scope object it drove

Turn (Engine) was three readonly fields that EditEngine reached through, as in
turn.cancellation.cancel(). ConversationTurnRunner (Engine) holds them privately
and exposes run, cancel and retargetTo. Reason: history was written from five
places across two classes because the loop sat outside the turn. Private fields
let the compiler hold the boundary. Commits cc23577, 0adc6a8.

## 4. Classes split along their collaborator sets

TurnStepService (Engine) held five collaborators for two jobs and became
ModelAsker and ToolCallExecutor. TurnConclusionService (Engine) carried three
statics beside two instance methods and became TurnOutcomes, all static, and
TurnEndingService. Neither half holds a collaborator it does not use. Commit ce12a69.

## 5. Named states instead of wrappers, nullables and optional fields

| Before                                              | After                                                  |
| --------------------------------------------------- | ------------------------------------------------------ |
| Attempt of ResolvedNote or null                     | TargetResolved, NoNoteBound, ResolutionFailed          |
| Outcome of string or null, null meaning keep going  | TurnEnded, TurnContinues, built by TurnStepOutcomes    |
| HarnessResult interface with six optional fields    | Four classes over HarnessResultKind, exhaustive switch |
| ToolCallOutcome interface built by object literals  | A class with of, refused and edited factories          |

Reason: a reader held two layers to learn one fact, and two callers re-collapsed
the nullable by hand. The factories set paired fields together, where each call
site had written result and refusal twice. Commits 2197a7a, 641ffc7, e5e7446.

## 6. Values named for content, with methods named for their reader

CommandEffect (Commands) became NoteOpenedByObsidianCommand, because every field
and method concerned which note opened; the old name said an effect occurred
without saying which. Its three describe methods became descriptionForModel and
descriptionForUser. The anonymous answer literal became ModelAnswer, and
askModel's five parameters became ModelRequest. Commit e5e7446, spec 15/5.

## 7. Mutable classes stopped wearing value object names

| Was              | Now                            | Shape it names     |
| ---------------- | ------------------------------ | ------------------ |
| SeenPaths        | PathsReturnedByVaultRepository | Consulted by guard |
| ChosenNotes      | NotesChosenByUserRepository    | Consulted by guard |
| TurnCancellation | TurnCancellationController     | A switch           |
| IterationBudget  | IterationCounter               | Spent, not held    |
| TurnBudget       | NotesOpenedCounter             | Spent, not held    |
| PromptBuilder    | PromptFactory                  | Builds an object   |
| ChainBudget      | AgentsMdChainFactory           | Builds an object   |

Six services whose names read as data took the Service suffix: TurnConclusion,
NoteChoice, UserQuestion, HarnessTools, SearchTools, TurnAskers. Turn became
ConversationTurnRunner and TurnIteration became TurnStepService. Locals and
test files followed. Commits 147f6d9, 0cfb41e, 5251645, f60fb4b, 62627c3.

## 8. Names qualified, and methods named for what they do

Seven types in commands gained the Obsidian qualifier, since outside the package
a command could be any kind: CommandRunner became ObsidianCommandRunner. Commits
e5e7446, 972d4a8, 7cd1f8f, b0cf846, ce12a69.

- recordEdit became storeCursorPositionAndWrittenNote (Engine), naming both effects
- stepTaken and answered became publishStepTaken and publishModelAnswer (Engine)
- editedTo became editEndPosition; writtenNotes became notesWritten
- noteSnapshot, which carried three things, split into noteContext and dateAndSkills (Engine)
- TurnStepResult became TurnStepOutcome, so one word names what a call decided

## 9. State placed in the scope that owns it

TurnSpend (Engine) groups the two counters that outlive a step but not the
turn, and is built inside run. NotesChosenByUserRepository is built inside
TurnRepository; the session-scoped PathsReturnedByVaultRepository lives in the
factory. The utterance is appended where it arrives, a detour through the
factory reverted so record-then-open reads where the text is. Commits 9799c26, 9098b15.

## 10. Forwarding-only subscriptions moved into hooks

SessionPanel (Session) held six useEffect subscriptions above its JSX. Five
that only dispatched became useEngineEvents; the one owning state became
useTargetNote. Each hook declares its own ports interface, which the props
extend. The component went from 83 lines to 51. Commit a3b0967.

## 11. Calls routed to the class holding what they need

ask_user and answer_from_search moved from HarnessTools to ToolDispatcher
(Engine), since neither reaches the vault. A guard whose comments claimed an
editor Obsidian reports but does not show was probed, disproved and removed;
the edit step names the note instead. Splitting askModel from its log was
reverted: it obliged callers to call two methods in order. Commits e5e7446,
96f8d26, a3f5342, df3d963, f60fb4b; spec 17/7, spec 18.

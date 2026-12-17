# Naming

How types, methods and locals are named. The name alone should answer "does this do something, or is this some data". Judge it as a reader who has not opened the file; having just written the class is not evidence.

## Types

- Name a service with an agent noun or a building block name: NoteEditor, SkillRepository. When no verb fits, split it before suffixing Service, and take the suffix only for what is left.
- Name a value object as a plain noun with no verb: ResolvedNote, EditOperation.
- Name a value for what it holds, not for who produced it, and name its methods for their reader: NoteOpenedByCommand over CommandEffect, descriptionForModel and descriptionForUser over describe.
- Name a union for the call that produces it, ending Outcome or Resolution, and name each state as the fact it asserts: SkillDeclarationOutcome over SkillDeclarationVerdict, SkillsNotReadThisSession over DeclarationInvalid.
- A class of static methods that construct is a Factory, not a Builder. A Builder accumulates across calls before producing, as aSettings().withCommand(...).build() does. Keep Builder where the thing assembled is a string.
- Use one word for one concept across the codebase: Result or Outcome, not both. Grep for the shape a new name resembles and take the word already in use.
- Qualify a generic domain word with its host system once the type leaves its package.

### The swappability test

Could a reader hold two instances with equal fields and swap them? If yes, the plain noun is honest and the type is a value. If not, the name needs a shape word:

- Consulted by a guard before a write: ...Repository.
- Handing out a signal or holding a switch: ...Controller.
- Spent rather than stored, often mutating on a read so a warning fires once: ...Counter. A budget, allowance or quota reads as a value and is a counter.

### Type names to avoid

- A name that could be either data or a service: EditEngine, SessionManager, NoteHelper, SkillData.
- A plural that holds one thing. TurnEdits holding one overwritten position promises a list it does not have.

## Methods

- Start every method name with a verb. A noun or a participle reads as data.
- Complete the sentence in the method name rather than letting the argument finish it. Read the name alone, with no call site in front of you.
- Name a method for every effect it has, and split a function named for one of the things it returns. A what-comment is a signal to rename, not to keep the comment.
- Prefix get when the method fetches or derives a value, and build when it constructs one that did not exist before the call. That covers every method that constructs, private helpers and static factories included: this.buildHarnessTools(), not this.harnessTools(). Never name one of, or with an of in it: NoteChoiceService.build(...) over NoteChoiceService.of(...), buildFromHistory over ofHistory.
- Name a checking service's one method for the checking: check, resolve, permits. One that returns a reason or null is named for the reason: findRefusalReason.

| Was                | Now                                     | What was wrong   |
|--------------------|-----------------------------------------|------------------|
| unknownSkills      | findUnknownSkills                       | Noun             |
| namesMissingFrom   | getSkillNamesNotInSession               | Unfinished       |
| declaringSkills    | buildSchemaDeclaringSkills              | Participle       |
| withSkillsArgument | buildParametersWithSkills               | Preposition      |
| skillRefusalFor    | refuseWhenDeclaredSkillsAreNotInSession | Noun, unfinished |
| recordEdit         | storeCursorPositionAndWrittenNote       | Hid an effect    |

### Exceptions

- A new method in an existing family takes that family's shape, even against these rules. declaresArgument(key) stays because stringsArgument and booleanArgument set the shape; has(name) becomes includesNameRead because both sibling repositories name their query includes.
- A static factory for one state of an outcome names the state rather than taking build: Outcome.success, ToolCallOutcome.refused.

## Locals, fields and parameters

- Name a local after the type it holds, not a shortcut or its state: turnRepository, not notes.
- Name a local holding a result wrapper for the wrapper, not the happy path. Named located, a failure check reads as the note failing rather than the lookup. Unwrap into a second local when the value is used more than once.
- Suffix Fn on anything whose value is a function: a function type alias, a field or a parameter. runFn, nowFn and readSettingsFn read as calls where run, now and readSettings read as a value the class holds. A collection of callbacks keeps its plural name, and an on-prefixed event handler such as onChange takes no suffix.

## Type names, before and after

| Was              | Now                             | What the new name says        |
|------------------|---------------------------------|-------------------------------|
| SeenPaths        | PathsReturnedBySearchRepository | Consulted, and by whom filled |
| ChosenNotes      | NotesChosenByUserRepository     | Consulted, and by whom filled |
| TurnCancellation | TurnCancellationController      | A switch, not a record        |
| IterationBudget  | IterationCounter                | Spent, not held               |
| PromptBuilder    | PromptFactory                   | Builds an object at once      |
| ConversationTurn | ConversationTurnRunner          | Acts, in its own words        |
| CommandEffect    | NoteOpenedByCommand             | What it holds, not its cause  |
| CommandRunner    | ObsidianCommandRunner           | Whose command, once exported  |
| TurnStepResult   | TurnStepOutcome                 | One word for one concept      |

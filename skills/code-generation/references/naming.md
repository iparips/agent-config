# Naming

Supporting detail for the Naming rules in SKILL.md: the swappability test, the factory and local rules, and before-and-after tables.

## The swappability test

Could a reader hold two instances with equal fields and swap them? If yes, the plain noun is honest and the type is a value. If not, the noun is lying, and the name needs a shape word.

- Consulted by a guard before a write: ...Repository.
- Handing out a signal or holding a switch: ...Controller.
- Spent rather than stored, often mutating on a read so a warning fires once: ...Counter. Two counters at the same count are swappable, which is what separates a counter from an entity.

## Failures to watch for

- A name that could be either: EditEngine, SessionManager, NoteHelper, SkillData. Each defeats the convention whichever kind it turns out to be.
- A plural that holds one thing. TurnEdits holding one overwritten position promises a list it does not have.
- A budget, allowance or quota. Each reads as a value and is a counter.
- Knowing what a class does. Having just read or written it is the state in which a plain noun feels active. That feeling is not available to the next reader.

## Methods

A method name is read on its own, in a stack trace or a call-site list, with no
argument beside it. Three tests, in order:

1. Does it start with a verb? A noun or a participle reads as a field.
2. Does it say get for a fetch and build for a construction? Reserve build for a
   value that did not exist before the call; get covers fetching and deriving.
3. Does the name finish its own sentence? If the argument completes it, the name
   is half-written.

| Was                | Now                                     | Which test it failed |
| ------------------ | --------------------------------------- | -------------------- |
| unknownSkills      | findUnknownSkills                       | Noun                 |
| namesMissingFrom   | getSkillNamesNotInSession               | Unfinished           |
| unreadRefusal      | someApplicableSkillsNotInSession        | Noun                 |
| declaringSkills    | buildSchemaDeclaringSkills              | Participle           |
| withSkillsArgument | buildParametersWithSkills               | Preposition          |
| skillRefusalFor    | refuseWhenDeclaredSkillsAreNotInSession | Noun, unfinished     |

### The family exception

A method joining an existing family takes that family's shape, even where these
tests would name it differently. The local convention is what the next reader
has in front of them.

- declaresArgument(key) stays, because stringsArgument and booleanArgument set
  the shape and the key completes the phrase at every call site.
- has(name) on a new repository becomes includesNameRead, because the two
  sibling repositories both name their query includes.

Static factories are the largest such family; see below.

## Factories and builders

- A class of static methods that construct is a Factory, not a Builder. A Builder accumulates across calls before producing, as aSettings().withCommand(...).build() does. Keep Builder where the thing assembled is a string.
- Name every factory method build..., private helpers included. this.buildHarnessTools() says something is constructed; this.harnessTools() reads as a getter for a field that does not exist.
- A static factory on the type it returns is the exception, and names the state it produces rather than taking build: Outcome.success, ToolCallOutcome.refused, UserQuestionService.unanswered. The type is already on the left of the dot, so build would say only what the return type says. Follow whichever shape the file already uses, and add to it rather than mixing both.

## Locals

- Name a local after the type it holds, not a shortcut or its state: turnRepository, not notes.
- Name a local holding a result wrapper for the wrapper, not the happy path. Named located, a failure check reads as the note failing rather than the lookup. Unwrap into a second local when the value is used more than once.

## Before and after

| Was              | Now                               | What the new name says        |
| ---------------- | --------------------------------- | ----------------------------- |
| SeenPaths        | PathsReturnedByVaultRepository    | Consulted, and by whom filled |
| ChosenNotes      | NotesChosenByUserRepository       | Consulted, and by whom filled |
| TurnCancellation | TurnCancellationController        | A switch, not a record        |
| IterationBudget  | IterationCounter                  | Spent, not held               |
| PromptBuilder    | PromptFactory                     | Builds an object at once      |
| ConversationTurn | ConversationTurnRunner            | Acts, in its own words        |
| CommandEffect    | NoteOpenedByCommand               | What it holds, not its cause  |
| CommandRunner    | ObsidianCommandRunner             | Whose command, once exported  |
| TurnStepResult   | TurnStepOutcome                   | One word for one concept      |
| recordEdit       | storeCursorPositionAndWrittenNote | Every effect it has           |

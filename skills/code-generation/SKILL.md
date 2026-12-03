---
name: code-generation
description: >
  Opinionated rules for writing and editing production or test code. MUST load before generating any
  new class, method, or test, AND before modifying any file that already exists. Owns size limits,
  function and file shape, package layout, class-splitting signals, naming tests, return shapes,
  where state may change, the DDD blocks that map code to the business rule in English, and
  the rule that the unchanged path stays unchanged when editing. Triggers: "generate a new class",
  "write a new method", "create a new service", "scaffold a new test", "edit existing code", "modify
  this class", "write a
  new file", "add a Java/Kotlin/etc source file", any task that writes to or modifies a source file.
  The rules are language-independent; read references/typescript.md for a TypeScript or React task.
  Composes with the language and framework skills the repo provides.
---

# Code Generation

Strict subset: only what an agent would not pick by default. Every rule holds in any language; mechanics that differ by language live in the references. Repo conventions belong in that repo's docs, not here.

## Glossary

- Tidy-up: any change to the existing path that is not strictly required by the new behaviour. Example: hoisting an if to an early return, inverting a boolean, renaming a local.

## Workflows

### Completing a Rename

Triggers: renaming a class, method, field, or file.

A rename is not finished when the code compiles. Sweep, then grep the old name across the repo and expect zero hits:

- Call sites, imports, the file's own name and its test file's name.
- Locals, parameters and private helpers derived from the old name or typed as the old class.
- Comments, doc strings, test describe blocks, and markdown under docs, which the compiler never checks.
- Method names: a NoteLocator whose method is open() reads as a leftover from the previous name.

### Injecting a Collaborator With a Shorter Lifetime

Triggers: a collaborator that exists per request, per turn, or per transaction, held by something that outlives it.

Do not pass it to every method instead. A collaborator threaded through each call is a constructor dependency in disguise.

- Build a factory for the shorter lifetime. It holds what outlives the scope, and what it builds takes what the scope owns through a constructor.
- Name the factory for the scope object it builds: TurnRunnerFactory builds a ConversationTurnRunner, and the runner is the turn.
- Give the scope object its collaborators as private fields and expose behaviour, not the fields. turn.cancellation.cancel() invites reaching through; turnRunner.cancel() does not.
- Build state inside the shortest scope that needs it, and record an input on the line after it arrives.

### Adding Constructor Dependencies

Triggers: any edit that needs to inject a new service into an existing class.

Append the new constructor parameter, field, and field assignment to the END of their lists. Never reorder existing ones, in the class or in test fixtures. A reorder the user asks for is its own change: two parameters of the same type swap silently, so update every call site in the same edit and run the tests.

### Before Finishing

Triggers: any task that wrote or edited a source file.

A limit with no checkpoint does not bite. Before reporting done:

1. List every file, function and package over the size limits, and propose the split.
2. Read each new or renamed class name as a reader who has not opened the file. Does it say it acts, or that it holds?
3. Check each constructor parameter is used by more than one method. One that is not marks a class to extract.
4. Grep for the old name after any rename.
5. Apply the deletion test to every comment you wrote, and count the ones over two lines.

## Rules

### Size limits and package layout

- Files: max 120 lines of code, excluding imports and doc comments. Declaration-only files (schemas, config, constants) are exempt.
- Functions and methods: max 20 lines. Count branches too: a switch with 16 cases is a candidate at any length.
- Packages: max 10 files, one purpose per directory.

### Functions and files

- Max 1 level of branching per function or lambda. Extract complex boolean expressions into named predicates.
- One level of abstraction per function. A body reads like a table of contents, delegating detail to the functions it calls.
- Place a function above the functions it calls, each caller directly above its callees.
- One class per file, named for the file. Prefer a class of static methods over free functions unless state is required, so a call site such as FileScanner.findMp4Files() names its source file.
- Prefer pure functions, and map or forEach over for and while loops. Hold state only where it expresses a class's intent.
- End every file with a newline.

- Group by subdomain first, then by building block inside it. One subdomain small enough to read at once groups by kind; several subdomains group by subdomain, and a subdomain that outgrows the file limit gains models, services and repositories folders inside its own folder. [references/packages.md](references/packages.md) has the three stages and when each applies.
- Never let a kind folder separate a value object from its only reader. That is the failure a models folder invites, and the reason the middle stage groups by subdomain rather than reaching for kind early.
- Keep at the package root only what spans the sub-packages, and write down the placement test for any boundary two folders could claim.
- Name a package after the service that owns it, and let that service be the package's entry point. A package with no single owner keeps a plural name rather than gaining a facade whose only behaviour is delegation.
- A value read by more than one package belongs to neither, but move it out only where it sits in a cycle or where an entry point would shut its readers out. Absent both, the dependency already points one way and a package of its own buys a boundary with nothing behind it. Read by one package, it stays beside its reader whatever folder it sits in.
- Repositories never live in a models folder. The test is a mutable collection surviving across calls, not the presence of methods: a value object may answer questions about itself.
- Construction that crosses a package boundary belongs in one wiring package, which owns no behaviour and is the only place allowed to reach another package's interior. [references/packages.md](references/packages.md) covers what that package holds.

### Splitting a class

Line count is a symptom. These signals say where the seam is; [references/splitting.md](references/splitting.md) walks one class through all five.

- Methods that all take the same object as a parameter belong on a class built around that object.
- Methods sharing a name prefix are a class the code has not written yet.
- A dependency used by one method leaves with that method.
- Collaborators serving disjoint sets of methods mark two classes; each half then holds only what it uses.
- Static builders and collaborator-holding methods go in separate classes.

### Blocks and state

Model with Evans' tactical building blocks, and pick the block before writing the class. Value object is the default for data: immutable, compared by its values, no identity. [references/blocks.md](references/blocks.md) maps each block to the part of speech it plays, so a reader can say the design aloud.

Code is a legible statement of the business rule. Before writing a class, say the rule in one English sentence, then check the classes are its nouns and the methods its verbs. A rule you cannot say aloud from the names is one the next reader reconstructs from bodies.

Before naming a new shape, grep the repo for the shape it resembles and take that name. A pattern already in the codebase under one word does not get a second.

- Repository means state held across calls, not durability; a Set or a field qualifies. The suffix says neither the scope nor whether the holder can supply what it was never given, so state both in the package or a comment.
- A value object never exposes a service. If a value seems to need one, the caller holds the service and passes the value in.
- A service never holds the state it operates on, or says why in a comment.
- State changes go through a repository, never by writing at whatever holds it. One writer per fact is what makes the change findable.
- No method mutates a parameter it was passed. Return the value and let the caller place it: resolve() over resolveInto(state).
- Split state by how long it lives, and give each lifetime its own repository. A live handle held across requests goes stale silently; the key it was resolved from fails loudly.
- Bundle parameters that always travel together into a value. A five-argument signature is kept in order by every caller; a value is kept in order once.
- Build a result through named static factories that set paired fields together: Outcome.refused(reason) sets result and refusal at once, where a literal lets one call site set the pair inconsistently.
- Pass data, not collaborators. A class that is not a factory takes values its caller read off its repositories, never the repository or service itself: the caller reads both lists and hands them over, so the callee can be checked without a fake.
- Reach for a callback parameter only where the caller genuinely varies the behaviour. A closure wrapping one repository method is a collaborator injected in disguise, and the data it would have fetched is the honest parameter.

### Naming

The name alone should answer "does this do something, or is this some data". Judge it as a reader who has not opened the file; having just written the class is not evidence. [references/naming.md](references/naming.md) holds the swappability test, the factory and local rules, and the before-and-after tables.

- Name a service with an agent noun or a block name: NoteEditor, SkillRepository. When no verb fits, split it before suffixing Service, and take the suffix only for what is left.
- Name a value object as a plain noun with no verb: ResolvedNote, EditOperation. A plain noun promises an immutable, swappable value, so a mutable, consulted or spent thing takes a shape name: ...Repository, ...Controller, ...Counter.
- Name a value for what it holds, not for who produced it, and name its methods for their reader: NoteOpenedByCommand over CommandEffect, descriptionForModel and descriptionForUser over describe.
- Qualify a generic domain word with its host system once the type leaves its package. Use one word for one concept across the codebase: Result or Outcome, not both.
- Name a method for every effect it has, and split a function named for one of the things it returns. A what-comment is a signal to rename, not to keep the comment.
- Start every method name with a verb. A noun or a participle reads as data: buildSchemaDeclaringSkills over declaringSkills, findUnknownSkills over unknownSkills.
- Prefix get when the method fetches or derives a value, and build when it constructs one. Reserve build for a value that did not exist before the call.
- Complete the sentence in the method name rather than letting the argument finish it: getSkillNamesNotInSession over namesMissingFrom. Read the name alone, with no call site in front of you.
- A new method in an existing family takes that family's shape, even against these rules: stringsArgument and booleanArgument make declaresArgument right, and two sibling repositories naming a query includes make has wrong.
- Suffix Fn on anything whose value is a function: a function type alias, a constructor parameter or field holding a callback, and a plain parameter taking one. runFn, nowFn, askFn and readSettingsFn read as calls where run, now, ask and readSettings read as a value the class holds. A collection of callbacks keeps its plural name, since the field is a list rather than a function; an on-prefixed event prop is already unambiguous and takes no suffix, so React's onChange and onSelect stay as they are.

### What a call returns

- Give a call with more than one non-trivial outcome a union of named states, one class per state, a narrowing predicate and an exhaustive switch. TargetResolved, NoNoteBound and ResolutionFailed replaced a wrapper around a nullable, where a success holding null had meant an unbound session.
- Treat a nullable wrapper, a boolean paired with an out-parameter, or a comment explaining what null means as the signal to look. If the meaning needs a sentence, it belongs in a type.
- Let each state carry only what it has. A failure carries the path it could not reach; a keep-going carries nothing.
- Collapse the states where a caller genuinely does not care, in one named method rather than at each call site.
- Do not reach for a union when the states are two and one carries nothing. A plain nullable with a one-line comment is enough.
- Name the union for the call that produces it, ending Outcome or Resolution, and name each state as the fact it asserts: SkillDeclarationOutcome over SkillDeclarationVerdict, SkillsNotReadThisSession over DeclarationInvalid. One word for the concept across the codebase, so a third word for the same shape is a new concept the reader has to learn.
- Include the narrowing predicate only where a caller reaches a state's own fields through it. A predicate no production caller uses is shape copied without its reason; the accessor collapsing the states is what most callers want.

### Where a call lands

- Route a call to the class that holds what it needs. A pass-through layer wraps an argument for the next layer to unwrap.
- Let a tool report and its owner react. A result travels back for the dispatcher to act on; the tool does not reach for the dispatcher's state.
- Keep a call and the record or log that must follow it inside one method. Two methods that must be called in order are a worse coupling than one parameter.
- Log only at the top level. Lower levels return an Outcome, success or failure with any errors it carries, and the entry point logs it.

### Comments

- Default to no comment. Add one only for what the code cannot say: why a decision was made, a non-obvious constraint.
- Two lines is the ceiling. Past that, either the reasoning belongs in the design doc or the code needs the rename the comment is compensating for.
- Apply the deletion test before keeping one: cut it, reread the code, and keep it only if something a reader needs is now missing. A comment that survives because it reads well is one that restates the code.
- Every class does not get a header. A class whose name and methods say what it is takes none; write one only where the reason for its existence is not visible from its members.
- A why comment states a verified fact. A guard built on an unverified claim about the platform is a hypothesis to probe first, and showing the fact usually beats refusing the action.
- No comment that restates the name, signature, or the line below it. No ceremonial doc comments that echo parameter names. No story numbers.
- Name each state of a union and each factory well enough to need no comment. The reason the union exists earns one line; the individual states do not.
- Comments, identifiers and string literals must not reference anything a contributor cloning the repo could not open: local vault paths, home directories, design-doc filenames. Issue keys, repo-relative paths and wiki URLs are fine.

### Existing files

The unchanged path stays unchanged. Add the new path beside it. Preserve comment text, names, formatting and structure on the existing path even when they look improvable. Renames and tidy-ups are their own PR. After every edit, re-read the changed lines and revert any not required by the change.

This section wins on the existing path; the framework skills win on the new path. [references/existing-files.md](references/existing-files.md) holds the full list and the byte-for-byte test.

---
name: code-generation
description: >
  Opinionated rules for writing and editing production or test code. MUST load before generating any new class, method, or test, AND before modifying any file
  that already exists. Owns size limits, function and file shape, package layout, class-splitting signals, naming tests, return shapes, where state may change,
  the DDD building blocks that map code to the business rule in English, and the rule that the unchanged path stays unchanged when editing. Triggers: "generate a new
  class", "write a new method", "create a new service", "scaffold a new test", "edit existing code", "modify this class", "write a new file", "add a
  Java/Kotlin/etc source file", any task that writes to or modifies a source file. The rules are language-independent. Composes with
  the language and framework skills the repo provides.
---

# Code Generation

Strict subset: only what an agent would not pick by default. Every rule holds in any language. Repo conventions belong in that repo's docs, not here.

Each topic has one owner: this file, or the reference the Before Writing Code table names. A reference holds all the rules on its topic, not extra detail on rules stated here.

## Glossary

- Tidy-up: any change to the existing path that is not strictly required by the new behaviour. Example: hoisting an if to an early return, inverting a boolean, renaming a local.

## Workflows

### Before Writing Code

Triggers: any task that will write or edit a source file.

Read each reference whose condition the task meets, before writing the code it governs. Where the task grows to meet another condition, read that one then.

| Read                                                     | Before                                                                           |
|----------------------------------------------------------|----------------------------------------------------------------------------------|
| [references/naming.md](references/naming.md)             | Naming or renaming a type, method, field or local                                |
| [references/class-design.md](references/class-design.md) | Writing or splitting a class, changing its externals or returns, or adding state |
| [references/packages.md](references/packages.md)         | Adding, moving or splitting a file or folder                                     |
| [references/typescript.md](references/typescript.md)     | Writing any TypeScript or React, after the references above that the task meets  |

### Completing a Rename

Triggers: renaming a class, method, field, or file.

A rename is finished when a repo-wide grep for the old name returns zero hits, including derived locals and helpers, comments, test names and docs.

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

1. Check the change against the Before Writing Code table. Read any reference whose condition was met and that you have not read, then fix what it catches.
2. List every file, function and package over the size limits, and propose the split.
3. Read each new or renamed class name as a reader who has not opened the file. Does it say it acts, or that it holds?
4. Check each constructor parameter is used by more than one method. One that is not marks a class to extract.
5. Apply the deletion test to every comment you wrote, and count the ones over two lines.
6. Check that each externals header and package diagram the change touches still matches the code.

## Rules

### Size limits

- Files: max 120 lines of code, excluding imports and doc comments. Declaration-only files (schemas, config, constants) are exempt.
- Functions and methods: max 20 lines. Count branches too: a switch with 16 cases is a candidate at any length.
- Packages: max 10 files, not counting a file that only declares what the package exposes.

### Functions and files

- Max 1 level of branching per function or lambda. Extract complex boolean expressions into named predicates.
- One level of abstraction per function. A body reads like a table of contents, delegating detail to the functions it calls.
- Place a function above the functions it calls, each caller directly above its callees.
- One class per file, named for the file. Prefer a class of static methods over free functions unless state is required, so a call site such as FileScanner.findMp4Files() names its source file.
- Prefer pure functions, and map or forEach over for and while loops. Hold state only where it expresses a class's intent.
- End every file with a newline.

### Splitting a class

Line count is a symptom. These signals say where the seam is:

- Methods that all take the same object as a parameter belong on a class built around that object.
- Methods sharing a name prefix are a class the code has not written yet. Drop the prefix once the class carries it.
- A dependency used by one method leaves with that method.
- Collaborators serving disjoint sets of methods mark two classes; each half then holds only what it uses. If both halves still take the same collaborators, the seam was wrong.
- Static builders and collaborator-holding methods go in separate classes.

A split moves each body byte for byte. It is not a cut at line 120, and it carries no renames: those are their own commits, or they hide which change broke a test.

### Comments

- Default to no comment. Add one only for what the code cannot say: why a decision was made, a non-obvious constraint.
- Two lines is the ceiling, except for an externals header and a package diagram. Past that, either the reasoning belongs in the design doc or the code needs the rename the comment is compensating for.
- Apply the deletion test before keeping one: cut it, reread the code, and keep it only if something a reader needs is now missing. A comment that survives because it reads well is one that restates the code.
- A class that reaches an external, itself or downstream, always gets a header, per [references/class-design.md](references/class-design.md) § Externals. Any other class whose name and methods say what it is takes none; write one only where the reason for its existence is not visible from its members.
- A why comment states a verified fact. A guard built on an unverified claim about the platform is a hypothesis to probe first, and showing the fact usually beats refusing the action.
- No comment that restates the name, signature, or the line below it. No ceremonial doc comments that echo parameter names. No story numbers.
- Name each state of a union and each factory well enough to need no comment. The reason the union exists earns one line; the individual states do not.
- Comments, identifiers and string literals must not reference anything a contributor cloning the repo could not open: home directories, design-doc filenames. Issue keys, repo-relative paths and wiki URLs are fine.

### Existing files

The unchanged path stays unchanged. Add the new path beside it. These rules win on the existing path; the framework skills win on the new path.

- Preserve comment text, names, formatting and structure on the existing path even when they look improvable.
- Adding a branch to the existing path is fine. Inverting one is not.
- Code extracted from the existing path keeps its body byte for byte: copy it, add the signature and any return the language needs, and stop. Turning `if (items.size() > 0) { save(items); }` into an early return on `items.isEmpty()` is a tidy-up.
- Do not reorder imports beyond what the formatter does.
- Renames and tidy-ups are their own PR, linked from this one's description.
- After every edit, re-read the changed lines and revert any not required by the change.

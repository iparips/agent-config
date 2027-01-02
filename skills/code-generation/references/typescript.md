# TypeScript

How to write the language-agnostic rules in TypeScript and React. This file adds no rule of its own and overrides none: each entry names the rule it implements. Where one seems to disagree with that rule, the rule wins.

## Data built through its named type

- Declare a class with readonly constructor parameter properties, and construct it with new or its static factory. Structural typing would accept an object literal of the same shape, so never satisfy the type with one.
- Return a changed copy from a method on the class, never from a spread such as { ...state, phase: 'x' }.

The rule covers data the codebase builds itself. These are not that, and take an interface or type alias:

- Behaviour contracts with more than one implementation, including test fakes.
- React props and other shapes a framework constructs.
- Wire formats: an external API's JSON, and anything crossing JSON.parse, structuredClone or a persistence boundary. A class instance does not survive the round trip, so the type would lie.
- Configuration objects, including persisted settings and their defaults.

## Unions of named states

- One class per state: give each a readonly kind field typed as const, and join them with a union type. Not an enum.
- Exhaustive switch: switch on kind with no default, so a state added without a branch fails to compile.
- Narrowing predicate, where the rule calls for one: type it hasFailed(): this is ResolutionFailed, not a plain boolean, so the caller needs no cast.
- Named static factories: put them on a class beside the union, since a union type has no statics. TurnStepOutcomes.keepGoing() says what the code decided; new TurnContinues() says which class it built.

## Hiding a package's parts

TypeScript has no package-private, so an index.ts does that job for a package that is a whole:

- Below the package's diagram, it holds named re-exports only, listing what outsiders may use. Never export *, which exposes a part without anyone deciding to.
- Code outside the package imports from its index. Code inside imports the file directly, never its own package's index.
- A subfolder's index is for its parent package. The parent's index re-exports by name what outsiders may use, so each package has one way in.
- A collection has nothing to hide, so it needs no index: import its files by path.
- Enforce it with a lint rule on import paths, since the compiler allows any path.

## Appending a constructor dependency

The end of the list means the end of the required parameters: insert before the first defaulted one. A required parameter after a defaulted one compiles, but forces every caller to pass undefined for the default.

## Wiring that only forwards events, in React

- The component holds what it decides. Subscriptions that only dispatch go into a hook.
- Each hook declares its own ports interface, and the component's props extend it, so the component passes props through without unpacking them.

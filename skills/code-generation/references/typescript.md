# TypeScript

Mechanics for the SKILL.md rules that differ by language. Read for any TypeScript or React task.

## Data shapes

Prefer a class over an interface or type alias for data the codebase builds itself. An interface plus an anonymous object literal states the type twice and checks it structurally; a constructor states it once and checks it nominally.

- Declare a class with readonly constructor parameter properties, and construct with new.
- Never satisfy a declared shape with an object literal, and never build one with a spread such as { ...state, phase: 'x' }. Add a method returning a new instance instead.

Keep an interface or type alias when a class would be wrong:

- Behaviour contracts with more than one implementation, including test fakes.
- React props and other shapes a framework constructs.
- Wire formats: an external API's JSON, and anything crossing JSON.parse, structuredClone, or a persistence boundary. A class instance does not survive the round trip, so the type would lie.
- Configuration objects, including persisted settings and their defaults.
- Discriminated unions whose literal tag drives a switch.

## Tagged unions and narrowing

- Write a union of classes with a readonly kind field typed as const over an enum, read by a switch with no default. A state added without a branch then fails to compile.
- Give the union a predicate that narrows: hasFailed(): this is ResolutionFailed, not a plain boolean. The caller reaches the failure's own fields without a cast, which an enum or boolean pair cannot give.
- Add a static factory class beside the union when call sites read better for it. TurnStepOutcomes.keepGoing() says what the code decided; new TurnContinues() says which class it built.

## Constructor parameters

When appending a constructor dependency, insert it before the first defaulted parameter rather than at the very end. A required parameter after a defaulted one is a compile error, and the append rule in SKILL.md means the end of the required list.

## React

- A component holds what it decides. Subscriptions that only dispatch go into a hook.
- Each hook declares its own ports interface, and the component's props extend it. The hook then names what it needs, and the component passes props through without unpacking them.

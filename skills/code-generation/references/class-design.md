# Class Design

Which building block a class is, where state lives, which externals it reaches, what a call returns, and which class a call belongs on.

## Pick the building block

Code is a legible statement of the business rule. Before writing a class, say the rule in one English sentence, then check the classes are its nouns and the methods its verbs. A rule you cannot say aloud from the names is one the next reader reconstructs from bodies.

Example rule:

> A customer can cancel an order until it ships, and gets back what they paid.

Model with Evans' tactical building blocks, and pick the building block before writing the class. The table's examples implement the example rule, except the factory, which it does not need.

| Building block | Part of speech     | What it is                                          | Example             | In the rule                                                                          |
|----------------|--------------------|-----------------------------------------------------|---------------------|--------------------------------------------------------------------------------------|
| Value object   | Noun               | Data, immutable, compared by its values             | Refund              | What they paid                                                                       |
| Repository     | Noun, consulted    | State held across calls, with a named scope         | OrderRepository     | Where an order is kept                                                               |
| Service        | Agent noun         | Does the thing its name says, holds no state        | OrderCanceller      | Can cancel                                                                           |
| Outcome        | The answer         | A union of named states, each carrying its own      | CancellationOutcome | Until it ships: OrderCancelled carries the refund, OrderAlreadyShipped the ship date |
| Factory        | Builder of a scope | Holds what outlives the scope, builds what does not | TurnRunnerFactory   | None                                                                                 |

- Value object is the default for data.
- A class that fits no row is one whose building block was never picked. There is no Policy or Judge building block: a rule with several ways to fail is a service that checks.
- Before adding a new shape, grep the repo for the shape it resembles and use that one.

### A service that checks

- It holds only the data it judges against, passed as values by its caller. Do not split the checking from that data: two classes where one holds what the other needs is a split with no seam.
- The order of its checks is the rule, so a comment saying why one precedes another belongs on the method.

## State

- Repository means state held across calls, not durability; a Set or a field qualifies. Its name says neither the scope nor whether the holder can supply what it was never given, so state both in the package or a comment.
- A service never holds the state it operates on, or says why in a comment.
- State changes go through a repository, never by writing at whatever holds it. One writer per fact is what makes the change findable.
- Split state by how long it lives, and give each lifetime its own repository. A live handle held across requests goes stale silently; the key it was resolved from fails loudly.
- No method mutates a parameter it was passed. Return the value and let the caller place it: resolve() over resolveInto(state).

## Externals

An external is anything outside the process that the code reads or writes: an API, a database, the file system, a queue, browser storage. A class that reaches one, itself or through any class downstream of it, opens with a header:

```text
/**
 * Cancels an order that has not shipped, and refunds what was paid.
 *
 * Externals:
 * - Orders database: reads, writes
 * - Payments API: writes
 */
```

- One sentence says the class's job. The list names every external it reaches, directly or downstream, and whether it reads or writes each.
- Name the external itself, not the class that wraps it.
- A change that adds or removes an external updates the header of every class upstream of it too.
- Add the header to an existing class only when the change touches that class or its externals.

## Data

- Declare a named type for data the codebase builds, and construct it through that type. An ad hoc literal that happens to match states the shape twice.
- To change a value, add a method on its type that returns a new instance. Do not copy its fields at the call site.
- Bundle parameters that always travel together into a value. A five-argument signature is kept in order by every caller; a value is kept in order once.
- Pass data, not collaborators. A service takes the collaborators it works with through its constructor. A method takes values its caller has already read, so it can be exercised without a fake. The exception is a build method or a static factory, which may take a repository or service to pass on to what it constructs, but never reads from it.
- A value object never exposes a service. If a value seems to need one, the caller holds the service and passes the value in.
- Reach for a callback parameter only where the caller genuinely varies the behaviour. A closure wrapping one repository method is a collaborator injected in disguise.

| Instead of                      | Pass                                 |
|---------------------------------|--------------------------------------|
| the repository                  | the list the caller read off it      |
| a hasRead(name) callback        | the names read, as an array          |
| an interface narrowing the turn | the two values the interface exposed |

## What a call returns

Count the outcomes its callers tell apart, not the ways it can fail inside.

- Two outcomes, one carrying nothing: return a plain nullable with a one-line comment saying what null means. A check that passes or gives a reason is this case, however many rules it applies.
- Callers act differently on which failure it was, or a failure carries more than its message: return a union of named states, one class per state, read by an exhaustive switch. TargetResolved, NoNoteBound and ResolutionFailed replaced a wrapper around a nullable, where a success holding null had meant an unbound session.

Signals that a union is missing: a nullable wrapper, a boolean paired with an out-parameter, or a null whose meaning needs more than one line.

For a union:

- Let each state carry only what it has. A failure carries the path it could not reach; a keep-going carries nothing.
- Each state writes its own message, rather than a caller reading a flag back out.
- Build a state through a named static factory that sets paired fields together: Outcome.refused(reason) sets result and refusal at once, where a literal lets one call site set the pair inconsistently.
- Collapse the states where a caller genuinely does not care, in one named method rather than at each call site.
- Add a narrowing predicate only where a caller reaches a state's own fields through it. ResolutionFailed.hasFailed earns its place because callers then read path and reason.

## Where a call lands

- Route a call to the class that holds what it needs. A pass-through layer wraps an argument for the next layer to unwrap.
- Let a tool report and its owner react. A result travels back for the dispatcher to act on; the tool does not reach for the dispatcher's state.
- Keep a call and the record or log that must follow it inside one method. Two methods that must be called in order are a worse coupling than one parameter.
- A class holds what it decides. Wiring that only forwards events goes in a unit of its own, which declares the ports it needs.
- Log only at the top level. Lower levels return what happened, with any errors it carries, and the entry point logs it.

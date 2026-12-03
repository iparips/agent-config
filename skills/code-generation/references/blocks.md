# Blocks

Supporting detail for Blocks and state in SKILL.md: which block to pick, and the
part of speech each plays when the design is said aloud.

## Say the rule first

Write the business rule as one English sentence before writing the class. Then
the blocks are its grammar:

> A guarded call declares the skills covering its utterance, every name is one
> the vault defines, and every name is one this session has read.

| Block        | Part of speech     | What it is                                          | Example                 |
| ------------ | ------------------ | --------------------------------------------------- | ----------------------- |
| Value object | Noun               | Data, immutable, compared by its values             | ApplicableSkills        |
| Repository   | Noun, consulted    | State held across calls, with a named scope         | SkillsReadRepository    |
| Service      | Agent noun         | Does the thing its name says, holds no state        | SkillDeclarationChecker |
| Outcome      | The answer         | A union of named states, each carrying its own      | SkillDeclarationOutcome |
| Factory      | Builder of a scope | Holds what outlives the scope, builds what does not | TurnRunnerFactory       |

A name that does not fit one of these rows is a class whose block was never
picked. There is no Policy or Judge block: a rule with several ways to fail is a
service whose name says it checks, returning an outcome.

## Services that decide

A rule with more than one way to fail is still a service. Name it for the
checking and let its return type carry the answer.

- It holds only the data it judges against, passed as values by its caller.
- It returns an outcome, never a bare boolean or a nullable string. A nullable
  string forces the caller to know that null means allowed.
- Its one method is named for the checking: check, resolve, permits.
- The order of its checks is the rule, so a comment saying why one precedes
  another belongs on the method.

Do not split the checking from the data it checks against. Two classes where one
holds what the other needs is a split with no seam.

## Outcome

The union shape SKILL.md mandates for a call with several non-trivial results.
Two conventions matter as much as the shape:

- Name the union for the call, ending Outcome or Resolution, and each state as
  the fact it asserts. TargetResolution has TargetResolved, NoNoteBound and
  ResolutionFailed; SkillDeclarationOutcome has SkillsDeclarationSatisfied,
  SkillsNotDeclared, SkillsNotDefinedByVault and SkillsNotReadThisSession.
- Add the narrowing predicate only where a caller reaches a state's own fields
  through it. ResolutionFailed.hasFailed earns its place because callers then
  read path and reason without a cast. A predicate no production caller uses is
  the shape copied without its reason.

Each state writes its own message, so the wording comes from the name rather
than from a flag read back out.

## Passing data rather than collaborators

Only a factory takes a repository or a service. Everything else takes the values
its caller already read.

| Instead of                      | Pass                                 |
| ------------------------------- | ------------------------------------ |
| the repository                  | the list the caller read off it      |
| a hasRead(name) callback        | the names read, as an array          |
| an interface narrowing the turn | the two values the interface exposed |

The test is whether the callee can be exercised without a fake. A checker taking
two arrays needs none; the same checker taking a turn needs a stub of it.

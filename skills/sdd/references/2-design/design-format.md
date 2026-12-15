# Design Doc Conventions

## Required Sections

In this order; drop a section only if it genuinely has no content for the story.

1. Goal: 1-2 sentences, what changes and why. Not a backstory.
2. Behaviour change: a comparison table (see below).
3. Behaviour sequence: one mermaid sequence diagram (see below).
4. New interfaces: the signature of every class, type and constant the change
   introduces (see below). Drop it only where the change adds none.
5. Other supporting sections as needed: an exception change, a helper extraction, and the replacement text for every doc the change makes stale, such as an architecture page.
6. Logging: prioritised table of log points (see below).
7. Unit tests: per [unit-tests-format.md](unit-tests-format.md), which
   also owns when it moves to its own file. Named for its level, since the
   checks a person runs by hand live in `1-requirements/acceptance-criteria.md`.
8. Build order: the commits in order, each leaving the suite green on its own. Move it to `2-design/tasks.md` where it would push the doc past the file limit.
9. Out of scope: bulleted list of things explicitly deferred. A choice the
   design leaves open is not out of scope: it is an open decision, and belongs
   in `2-design/decisions.md` per [../decisions-file-format.md](../decisions-file-format.md).
10. References: requirements link, investigation links, and exact source file paths with line numbers for every site the design touches - today's line, not "around line 100".

## Behaviour Change Table

Header: `Concern | Today | New`. One row per dimension that changes; cover at
minimum the outcome, log level, metric, report entries, side effects, and return
type if it changes. Pad cells so columns align in the source.

## Behaviour Sequence Diagram

One combined sequence diagram under a single H2 heading, never separate as-is
and to-be diagrams: an outer `alt` carries both, today's behaviour and the
proposed. Load the mermaid skill before drawing; it owns every styling and
syntax rule.

Participants:

- The external trigger at the top, named as the source system names it (queue,
  topic, endpoint, or scheduled job).
- Each layer the call traverses, named after the real class.

Inside the proposed branch, nest `alt` blocks for the outcome cases the caller
can observe (e.g. all-missing vs some-missing vs none-missing). Keep predicates
out of branch labels and in a `Note over` line instead: more readable, and
within what the mermaid skill allows.

Use `Note over` lines, one line each, for invariants, batching choices, and any
"collect, do not throw" semantics the arrows alone cannot convey.

Colour every new call green, so a reader sees what the change adds without
reading each label. Mermaid cannot colour one arrow, so wrap each run of new
calls, and their returns, in `rect rgba(46, 160, 67, 0.35)` ... `end`. The
translucent green reads in light and dark themes alike. Add a legend line under
the diagram: `Green: calls the change adds.`

## New Interfaces Section

Every class, type, constant and public method the change introduces, as a
signature. A builder should be able to create the files from this section alone,
and a reviewer should see the whole shape without opening the diagram.

One fenced block per file the change adds, in the target repo's language, headed
by a prose line naming the file path and what the type is for. Order the blocks
in build order, so the section reads as the build does.

What goes in a block:

- The type declaration, its constructor parameters, and every method another
  file calls, each with its parameter and return types.
- Exported constants the change adds, with their values.
- A one-line comment above anything whose name does not say why it exists.

What stays out:

- Method bodies. A signature plus the pseudocode already in the unit-test plan
  says what the method does; a body here is the code written twice, and the copy
  in the design is the one that goes stale.
- Private helpers. They are the builder's to choose, and naming them here
  freezes a decision the design has no reason to make.
- Anything the change does not introduce. A method added to or changed on an
  existing class sits inside a stub of that class, holding only the members the
  change touches, never as a bare signature under a file path. A file can hold
  more than one type, and the builder should not open it to learn which one
  gains the method.
- Where a constructor gains a parameter, every existing construction site, listed under the stub with where its new argument comes from.

```typescript
// src/report/scope-files.ts
class ScopeFiles {
  static isInScope(path: string, config: Config): boolean {} // new
  static list(root: string, config: Config, onlyPaths: string[] | null = null): string[] {} // gains onlyPaths
}
```

Mark a changed signature on an existing type rather than implying it is new. The
text-generation skill's `(new)` marker covers the types; inside a stub, a
trailing comment on each method says new, or what changed.

## Logging Section

A table of the log points the story should add or change.

Header: `Priority | Point | Level | Message shape`.

- Priority: 1 = highest. Rank by debuggability - high if its absence would leave
  an on-call engineer blind on this path. Rough order: failure and error paths;
  state transitions and outcomes (counts, ids); entry and exit of the touched
  method at DEBUG.
- Point: the method or site the log sits at.
- Level: ERROR / WARN / INFO / DEBUG.
- Message shape: static prefix plus placeholders, not a full sentence.

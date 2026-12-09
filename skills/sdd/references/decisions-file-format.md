# Decisions File Format

One file per spec, holding every open decision and every assumption the spec
rests on. It is where the user reviews what is unsettled without reading the
requirements and the design to find it.

The file replaces the Questions section in both. Requirements and design carry
no Questions heading of their own; they link here. One home means a resolved
decision cannot go stale in a second copy.

## Location

`3-decisions.md` in the spec folder, directly after the requirements that
surfaced the first of them. It sorts ahead of the design because a blocking
decision gates the design being written at all, and it keeps gaining entries as
the design is written: the Design section below is filled in then.

## Sections

Frontmatter, then:

- Requirements: decisions and assumptions about what is being built
- Design: decisions and assumptions about how

Each section holds a Decisions and an Assumptions list, in that order. Omit a
heading with nothing under it rather than writing "None".

## A Decision

Something the spec cannot settle on its own, and a person must answer. One h3
per decision, numbered and carrying its state:

```markdown
### D3: Where does a between-turns retarget go? [open, blocking]

The transcript records each turn as a list of steps. Retargeting is when the
user switches the turn to a different note. A step is created just before the
model is called, so a retarget while no turn is running has no step to go in.

Scenario: the user opens Groceries while idle, then says "add milk". The panel
calls TranscriptRecorder.recordRetarget, then starts the turn.

- Attach to the next turn: the recorder holds the retarget until "add milk"
  starts, and the transcript shows it as that turn's first step.
- Own section: the recorder writes a "Retargeted to Groceries" line straight
  away, above the "add milk" turn.

Impact on the consumer: a user reading the transcript to find out why milk
landed in Groceries. Attached, the switch looks as if "add milk" caused it.
In its own section, the user sees they switched before speaking.

| Option                           | Cost                                       |
| -------------------------------- | ------------------------------------------ |
| Attach to the turn that follows  | Reads as part of a turn it preceded        |
| A transcript section of its own  | A new section kind, outside the per-turn structure |

Blocks the transcript half of the build. The panel step does not depend on it.

Recommend its own section: the record should say when a retarget happened.
```

State is one of:

- `[open, blocking]` - work cannot start, or starts in the wrong direction
- `[open]` - wants an answer, but the build proceeds without it
- `[resolved YYYY-MM-DD]` - answered, with the answer in the body

Mark blocking only where a wrong guess means rework. A decision a builder can
defer is open, not blocking.

Close every open decision with a one-line recommendation. An open decision the user leaves unanswered resolves to it, with "Taken by default" in place of who made it.

A resolved decision stays in the file. Add the answer and who made it as the
first line of the body, leaving the options table beneath:

```markdown
### D3: Where does a between-turns retarget go? [resolved 2026-09-16]

Its own transcript section. The user: attaching to the next turn misreports when it
happened, and that is the thing the record exists to say.
```

The record of why survives into the archived spec, which is the point. Order
the file open first, blocking above non-blocking, resolved last.

### Writing For A Cold Reader

Write each decision for a reader who knows the product but not the code: the
user reviewing it a week later, or a fresh session. They should be able to
choose without opening the requirements, the design or the source.

- Open with the situation in plain terms. Define each term the spec coined, and
  each name from the code, the first time it appears in the decision.
- Give one concrete scenario: a client calls a supplier, and the supplier
  behaves differently depending on the answer. Name both, give a realistic
  input, and say what happens under each option. The scenario is what lets the
  reader feel the difference.
- Name one particular consumer of the supplier's result, such as a user, the
  model, or a calling class, and say what that consumer sees or does
  differently under each option. A difference in internals with no consumer
  who notices it is not yet a decision worth asking.
- Keep the table's Cost column to what the reader would notice or pay for.
- Never point at another decision as the explanation. "When the model sends it
  is D5" leaves the reader to look it up; say what D5 settles in a clause.

## An Assumption

Something the spec proceeds on without confirming. Not a question, because the
work does not wait for it: a statement, plus what happens if it turns out wrong.

One bullet each, no numbering:

```markdown
- Obsidian fires file-open with null when a tab holds no file. The typings
  declare the callback as `(file: TFile | null)`, and switching between two
  tabs holding notes does retarget. If it fires nothing for an empty tab, the
  fix needs another event to hang off and the design's seam moves.
```

Every assumption names its consequence. One that does not is a note, and notes
belong in the artefact they annotate.

Promote an assumption to a decision when the cost of being wrong is rework
rather than a smaller edit.

## Writing It

The file is written alongside the artefact it covers, not after. A requirements
phase that surfaced three questions writes them here as it goes, and the
requirements file links to them rather than restating them.

An empty file is a real answer and worth writing: a spec with no open decisions
says so, which is what tells a fresh session it can start.

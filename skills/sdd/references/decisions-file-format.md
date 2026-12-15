# Decisions File Format

One file per stage, holding every open decision and every assumption that
stage rests on. It is where the user reviews what is unsettled without reading
the requirements or the design to find it.

The file replaces the Questions section in both. Requirements and design carry
no Questions heading of their own; they link to their stage's file. One home
means a resolved decision cannot go stale in a second copy.

## Location

`decisions.md` in two stage folders:

- `1-requirements/decisions.md`: decisions and assumptions about what is being built
- `2-design/decisions.md`: decisions and assumptions about how

D numbers run on across both: the design's first decision takes the number after
the last requirements one, so a D number names one decision in the whole spec.

## Sections

Frontmatter, then a Decisions and an Assumptions list, in that order. Omit a
heading with nothing under it rather than writing "None".

## A Decision

Something the spec cannot settle on its own, and a person must answer. One h3
per decision, numbered and carrying its state:

```markdown
### D3: Where does a between-turns retarget go? [open, blocking]

A retarget, the user switching the turn to another note, can happen while no
turn is running, and the transcript has no step to put it in.

Scenario: the user opens Groceries while idle, then says "add milk". Someone
reading the transcript later wants to know why milk landed in Groceries.

- Attach to the next turn: the switch shows as the first step of "add milk",
  so it looks as if the instruction caused it.
- Own section: a "Retargeted to Groceries" line sits above the "add milk" turn,
  so the reader sees the switch came first.

| Option                          | Cost                                               |
| ------------------------------- | -------------------------------------------------- |
| Attach to the turn that follows | Reads as part of a turn it preceded                |
| A transcript section of its own | A new section kind, outside the per-turn structure |

Blocks the transcript half of the build. The panel step does not depend on it.

Recommend its own section: the record should say when a retarget happened.
```

State is one of:

- `[open, blocking]` - work cannot start, or starts in the wrong direction
- `[open]` - wants an answer, but the work can proceed on its recommendation
- `[resolved YYYY-MM-DD]` - answered, with the answer in the body. The date is the day it was answered, and is never left off: a bare `[resolved]` says nothing of when, and a date written only in the body is missed by a reader scanning the headings

Mark blocking only where a wrong guess means rework. A decision whose recommendation can stand unanswered is open, not blocking.

Close every open decision with a one-line recommendation. A non-blocking decision the user has not answered stays open while they talk the decisions through. When they say to go on to the stage's review, it resolves to its recommendation, with "Taken by default" in place of who made it. No decision leaves its stage open.

A build has no stop to wait at. A non-blocking decision raised during one takes its recommendation at once, and the build's report flags it.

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

Write each decision for a reader who knows the product but has read none of the spec and none of the code: the user reviewing it a week later, or a fresh session. The test is that they can choose after one read, without asking what a word means and without opening another file.

Four parts, in this order, each said once:

1. The question, as the h3 title, in plain words. No term the spec coined and no finding or decision number. Name the options by what happens ("fix now, or wait"), never by where the work sits ("here or there").
2. One real instance of the problem, before any general statement: the actual file, screen or message, its text quoted, and what happens today in two or three steps. Then one sentence widening it, such as "three other checks have the same mismatch".
3. One scenario, or two where the options diverge in different cases: a realistic input in one lead-in line, naming the consumer who sees the result, such as a user, the model or a calling class. Then one bullet per option saying what that consumer sees.
4. The options table, with what each costs the reader.

- A category is not an explanation. "Four checks have no matching ask" tells the reader nothing until one check is shown failing.
- Use the plain word, or define each term the spec coined and each name from the code as it first appears.
- The scenario carries the detail. Anything the explanation would repeat from it comes out of the explanation.
- A difference no consumer notices is not yet a decision worth asking. Where either option costs only a few lines, say so in one line, so the reader knows how little rides on it.
- Keep the table's Cost column to what the reader would notice or pay for, and never restate a scenario bullet in it.
- Hold every bullet to one or two sentences. A bullet that needs a third is two bullets, or carries detail the decision does not need.
- Never point at another decision, finding or spec as the explanation. "When the model sends it is D5" leaves the reader to look it up; say what D5 settles in a clause.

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

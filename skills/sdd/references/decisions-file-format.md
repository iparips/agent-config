# Decisions File Format

One file per stage, holding every open decision and every assumption that stage rests on. It is where the user reviews what is unsettled without reading the requirements or the design to find it. Requirements and design carry no Questions section of their own: they link to their stage's file.

## Location

`decisions.md` in two stage folders:

- `1-requirements/decisions.md`: decisions and assumptions about what is being built, and a build's parked review findings where the design was skipped
- `2-design/decisions.md`: decisions and assumptions about how

D numbers run on across both: the design's first decision takes the number after the last requirements one, so a D number names one decision in the whole spec.

## Sections

Frontmatter, an h1, then one h2 per decision, then an h2 Assumptions list. Omit a heading with nothing under it rather than writing "None".

## A Decision

Something the spec cannot settle on its own, and a person must answer. Each is a mini ADR, in the adr skill's shape cut down: an h2 numbered and carrying its state, then h3 sections for the problem, each option and the recommendation.

```markdown
## D3: Where does a between-turns retarget go? [open, blocking]

Blocks the transcript half of the build. The panel step does not depend on it.

### Problem

A retarget, the user switching the turn to another note, can happen while no turn is running, and the transcript has no step to put it in.

Scenario: the user opens Groceries while idle, then says "add milk". Someone reading the transcript later wants to know why milk landed in Groceries.

### Option 1: Attach To The Turn That Follows

The switch is logged as the first step of the next turn. The reader sees it as the first step of "add milk", as if the instruction caused it.

Pros
- Every step still sits in a turn.

Cons
- A retarget with no turn after it never shows.

### Option 2: A Transcript Section Of Its Own

The switch gets its own line between turns. The reader sees "Retargeted to Groceries" above the "add milk" turn.

Pros
- A retarget shows even when no turn follows.

Cons
- A new section kind, outside the per-turn structure.

### Recommendation

Option 2: the record should say when a retarget happened.
```

State is one of:

- `[open, blocking]` - work cannot start, or starts in the wrong direction
- `[open]` - wants an answer, but the work can proceed on its recommendation
- `[resolved YYYY-MM-DD]` - answered, with the answer in the body. The date is the day it was answered, and is never left off: a bare `[resolved]` says nothing of when, and a date written only in the body is missed by a reader scanning the headings

Mark blocking only where a wrong guess means rework, and say what it blocks in one line under the h2. A decision whose recommendation can stand unanswered is open, not blocking.

Close every open decision with a one-line recommendation. A non-blocking decision the user has not answered stays open while they talk the decisions through. When they say to go on to the stage's review, it resolves to its recommendation, with "Taken by default" in place of who made it. No decision leaves its stage open.

A build has no stop to wait at. A non-blocking decision raised during one takes its recommendation at once, and the build's report flags it.

In a project, settling a decision also takes its row out of Outstanding Decisions in the project's `index.md`, in the same edit, whether the user answered in the chat or in the file. Raising one adds a row.

A resolved decision stays in the file. Add the answer and who made it as an h3 Decision first under the h2, leaving the rest beneath:

```markdown
## D3: Where does a between-turns retarget go? [resolved 2026-09-16]

### Decision

Option 2. The user: attaching to the next turn misreports when it happened, and that is the thing the record exists to say.
```

Order the file open first, blocking above non-blocking, resolved last.

### Writing For A Cold Reader

Write each decision for a reader who knows the product but has read none of the spec and none of the code: the user reviewing it a week later, or a fresh session. The test is that they can choose after one read, without asking what a word means and without opening another file.

Its parts, in this order, each said once:

1. The question, as the h2 title, in plain words, with no term the spec coined and no finding or decision number. Name the options by what happens ("fix now, or wait"), never by where the work sits ("here or there").
2. Problem: one real instance, before any general statement: the actual file, screen or message, its text quoted, and what happens today in two or three steps. Then one sentence widening it, such as "three other checks have the same mismatch". Then one scenario: a realistic input in one lead-in line, naming the consumer who sees the result, such as a user, the model or a calling class.
3. One h3 per option, numbered, named by what happens: a short description of what the option does and what that consumer sees in the scenario, then Pros and Cons as label lines, each over a bullet list. Where the options diverge in two different cases, give both scenarios in the Problem and say what each shows under every option.
4. Recommendation: the option by its number, and why in a sentence.

- A category is not an explanation. "Four checks have no matching ask" tells the reader nothing until one check is shown failing.
- The text-generation skill's Writing For A Cold Reader checks apply, terms coined in the spec and names from the code included.
- The scenario and each option's description carry the detail. Anything the Problem would repeat from them comes out of it.
- A difference no consumer notices is not yet a decision worth asking. Where either option costs only a few lines, say so in one line, so the reader knows how little rides on it.
- Pros and Cons hold what follows beyond the scenario: what the reader gains or pays for elsewhere. Never restate the description in them. Every option gets at least one of each.
- Hold every bullet to one or two sentences. A bullet that needs a third is two bullets, or carries detail the decision does not need.
- Never point at another decision, finding or spec as the explanation. "When the model sends it is D5" leaves the reader to look it up; say what D5 settles in a clause.

## An Assumption

Something the spec proceeds on without confirming. Not a question, because the work does not wait for it: a statement, plus what happens if it turns out wrong.

One bullet each, no numbering:

```markdown
- Obsidian fires file-open with null when a tab holds no file. The typings declare the callback as `(file: TFile | null)`, and switching between two tabs holding notes does retarget. If it fires nothing for an empty tab, the fix needs another event to hang off and the design's seam moves.
```

Every assumption names its consequence. One that does not is a note, and notes belong in the artefact they annotate.

Promote an assumption to a decision when the cost of being wrong is rework rather than a smaller edit.

## Writing It

Write the file alongside the artefact it covers, not after.

An empty file is a real answer and worth writing: a spec with no open decisions says so, which is what tells a fresh session it can start.

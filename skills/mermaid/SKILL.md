---
name: mermaid
description: >
  Mermaid diagram conventions for local and wiki rendering. MUST load before creating, updating,
  editing, or debugging any Mermaid diagram (sequenceDiagram, flowchart, etc.), including parse errors.
  If a Mermaid parse error appears in user input, load this skill before attempting any fix.
  Must successfully load before ANY changes to Mermaid diagrams, no exceptions. If the skill cannot
  be loaded, STOP and ask the user for help before editing the diagram.
---

# Mermaid Diagrams

Three rules carry most of the weight, detailed in the sections below: no theme and no background rect, ever; bracketed system suffix on anything whose name does not identify its codebase; a collaborator-dependency flowchart in place of a UML class diagram unless the user asks for UML.

Syntax-level failures live in [references/parser-pitfalls.md](references/parser-pitfalls.md). Load it when a diagram will not parse or render, or before using punctuation the safe defaults below do not cover. Do not load it for a routine diagram.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- text-generation - the system-suffix rule every participant, node, subgraph and class follows, and the reasoning behind it.

## Verify

After writing or editing a diagram, render the file it lives in with `mmdc`, the Mermaid CLI, which is installed globally:

```bash
cd <scratchpad> && mmdc -i <absolute path to note.md> -o out.md
```

- It renders every `mermaid` block in the note. It prints a ✅ per diagram, or the parse error and its line.
- Run it from a scratch directory, because it writes the SVGs and a copy of the note beside `-o`. Never point `-o` into a repo or a vault.
- A diagram is not done until it renders. On a parse error, load the parser-pitfalls reference before fixing it.
- If `mmdc` is missing, say so and give `npm i -g @mermaid-js/mermaid-cli`. Never skip the check silently.

Sequence example:

```mermaid
sequenceDiagram
    participant Checkout as CheckoutService [Orders]
    participant Stock as StockReservationService [Inventory]
    participant Gateway as PaymentGatewayClient [Payments]

    Checkout->>Stock: reserveItems
    Checkout->>Gateway: chargeCard
```

## Safe defaults

- Any flowchart label with punctuation goes in a quoted rectangle: `Foo["label, with punctuation"]`.
- `alt` / `else` / `loop` / `opt` labels are a plain quoted string. Keep predicates out of the label and put them in a `Note over`.
- Participant aliases are unquoted, carry no parens, slashes, or commas, and are never a sequence keyword such as `Details`, `Links` or `Box`.
- Note and arrow text takes no `?`, no `;`, no backtick, and no paired `'quotes'`.

## Diagram type

- Sequence diagram for a call flow. Flowchart for structure, dependencies, or a map.
- For a class-diagram request, use a collaborator-dependency flowchart. Each box carries the collaborator name and one `Responsibility:` line saying why it exists. Use native `classDiagram` only when the user explicitly asks for UML syntax such as methods, fields, inheritance, or interfaces.
- Mindmaps cannot be colour-coded by class and cannot link across branches. When either is needed, use a flowchart with subgraphs and `classDef`, and say why the mindmap was not used.

## Local Rendering (Default)

Target: Mermaid editor, Obsidian, markdown preview.

### Style

- Use `flowchart LR`, so that arrows go from left to right, in a dependency or build-order graph too
- Subgraphs with quoted titles
- Nodes with quoted labels
- `<br/>` for multi-line content
- Disambiguate systems with a bracketed suffix: `OrderExportService [Orders]`
- Every participant, node, subgraph and class carries the suffix, not only the ones that look ambiguous. The text-generation skill owns that rule and the reasoning behind it
- A message label inherits the system of the participant it points at, so it takes a suffix only when it names an entity from a different system
- Mark anything the change introduces inside the same brackets: `DiscountCodeResolver [Orders, new]`. A message label naming a new type keeps the marker even though it inherits the system: `resolve [new]`
- Do not use dash suffixes or parenthetical suffixes for system disambiguation, such as `OrderExportService-Orders` or `OrderExportService (Orders)`

### Formatting

- Capitalise all words in box headings, subgraph titles, and node headings

### Legend

Every flowchart arrow is a uses-relationship, and every flowchart has a legend directly beneath it saying so, and saying what each colour means. A reader moving between diagrams never has to work out what an arrow means.

- The arrow points from client to supplier: from the one that calls, reads or needs, to the one it calls, reads or needs. Legend: `Arrows: uses-relationship (client to supplier).`
- This holds for a dependency or build-order graph too. The later piece points to the earlier one it needs.
- Data flow is not an arrow direction. Put what moves in the arrow's label.
- The one exception is a format file that defines another meaning for a diagram where nothing uses anything, such as the path a reader took. Its legend names that meaning.
- A second line names every colour the diagram uses, and no other: `Colours: Green: built. Blue: designed, not built.` A diagram with no colours of its own has no such line.
- Each diagram carries its own legend, even where several share one. Never link to a colour key elsewhere.
- Place the legend as plain text immediately after the closing fence, before any longer notes.

## Modelling Rules

- Solid arrows point from client to supplier. The initiator is the tail; the thing called or read from is the head. This holds even when data flows the other way. A consumer reading from a queue is the client, so draw `Consumer->>Queue: read` and return the payload on a dashed reply, never `Queue->>Consumer`. Use dashed arrows only for returns, never to dodge the direction rule.
- Participants are concrete classes or services, never method names. A method belongs to a class: make the class the participant and the method the message.
- Solid-arrow labels are the method name being called, not a prose description. `Svc->>Repo: getAllEntity`, not `Svc->>Repo: fetch the scoped ids`. Dashed-return labels are the returned type or value. Explanation goes in a `Note` or in prose under the diagram.
- A subclass and its base class are one object, not two participants. Two participants with arrows both ways reads as a cyclic dependency but is a self-call across the inheritance boundary. Collapse them, label the participant `SubClass extends BaseClass`, and show inherited-method or template-method callbacks as a `Note over`. Only true cross-object calls get arrows.
- Use `Note over` for invariants, batching choices, and collect-do-not-throw semantics that arrows cannot convey. One line each.

## Theme & Contrast

### Canonical recipe - use this for sequence diagrams by default

```
\`\`\`mermaid
sequenceDiagram
    participant A
    participant B

    A->>B: entry message
    Note over A: setup note

    Note over A,B: PHASE A
    ...

    Note over A,B: PHASE B
    ...

    B-->>A: return
\`\`\`
```

Phases are delimited by `Note over A,B: PHASE X` lines alone.

Collaborator-dependency flowcharts follow the same recipe:

```mermaid
flowchart LR
    Caller["CallerService [Orders]<br/>Responsibility: owns the use case boundary by coordinating the workflow"]
    Supplier["SupplierService [Issue Domain]<br/>Responsibility: owns the source of truth by supplying issue data"]

    Caller --> Supplier
```

Do not use per-class white fill to solve background contrast.

### Background rects: do not use them

- No wrapper rect around the diagram body, and no per-phase rects inside it.
- No pale tints such as `rgb(230, 245, 255)`, `rgb(232, 245, 232)`, `rgb(245, 235, 220)`. They render as low-contrast washes that bury the text inside.
- No `rgba(..., 0)` (fully transparent). Mermaid hides the outline along with the fill.
- A `rect` is for genuine visual emphasis on a few lines, for example marking the changed steps in a design doc. It is not a background or a grouping device.

### Colour coding by category

When nodes carry a category, define one `classDef` per category and assign with a `class` line. The mapping goes in the [legend](#legend), because colour alone does not carry meaning. `classDef` works in flowcharts, not in mindmaps.

### Fallback hammer - when a renderer still mangles contrast

```
%%{init: {'theme':'base', 'themeVariables': {'noteTextColor':'#000', 'sequenceMessageColor':'#000', 'actorTextColor':'#000', 'primaryTextColor':'#000'}}}%%
```

`base` exposes all CSS variables for explicit override. Reach for this only after the plain no-theme diagram has failed in a specific renderer, and say which renderer forced it.

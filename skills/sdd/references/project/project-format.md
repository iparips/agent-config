# Project Format

The folder a large feature gets: what holds for the whole of it, then one ordinary spec per feature. [../feature-size.md](../feature-size.md) says when a feature is large enough.

## The Tree

```text
2026-09-18-proj-large-slug/
├── index.md                      # Status of every section and feature
├── 1-motivation/
│   └── 1-motivation.md
├── 2-requirements/
│   ├── 1-requirements.md
│   ├── 2-feature-map.md
│   ├── 3-acceptance-criteria.md
│   ├── 4-decisions.md            # Every section has its own, once it has one
│   └── 5-review.md               # Every section with a cold review has its own
├── 3-wireframes/
│   ├── 1-index.md
│   └── 2-<view>.svg
├── 4-architecture/
│   ├── 1-architecture.md         # The systems diagram; links the next two
│   ├── 2-containers.md
│   ├── 3-components.md
│   └── 4-<system>-facts.md       # What an outside system does, checked
├── 5-work-sequence/
│   └── 1-work-sequence.md
└── 6-features/
    ├── 1-<feature>/              # Laid out as any spec folder
    │   ├── index.md
    │   ├── 1-requirements/
    │   ├── 2-design/
    │   └── 3-build/
    └── 2-<feature>/
        └── index.md              # Not started: its index alone
```

- The project folder is placed as a spec folder is, and named with `proj-` before its slug, per [../artifacts-directory.md](../artifacts-directory.md) § Where A Spec Goes.
- A section's main file is `1-`, even while it is alone, since decisions and reviews join it. Other files take the next free number.
- A project whose features change no screen has no wireframes. The section folders after it then move up a number.
- A feature folder is numbered in the order first planned, and keeps its number when the order changes. The work sequence holds the order.
- Inside a feature folder, every rule for a spec folder holds.

## What Goes At The Top

A fact or rule sits in a section when two or more features need it, and in the feature otherwise. A feature links to it and never restates it. Where a feature finds a section wrong, the section is changed first.

## The Sections

### Motivation

- The problem, who has it, and one real scenario of it today.
- What is different once the project is done, and what it does not try to solve.

### Requirements

High level: the scope, the rules every feature follows, and what is out of scope. A behaviour that only one feature has belongs to that feature's requirements.

`feature-map.md` says how the scope splits into features:

- One table: feature, what the user can do once it is built, and size. A feature that only prepares another says which.
- Each feature leaves a working product, and is worth building if the next one never comes.
- Where one feature stops and its neighbour starts, wherever a reader could place something in either.

`acceptance-criteria.md`, per [its format](../1-requirements/acceptance-criteria-format.md), holds the checks that cross features. Each names the feature it waits for.

### Wireframes

The whole flow across features, per [../2-design/wireframes-format.md](../2-design/wireframes-format.md). A feature's own design draws the views it changes in detail.

### Architecture

High level: three C4 diagrams, each opening up a box of the one before, with every box marked built or not:

1. Systems: the product, its users and the outside systems. Every box and arrow names its technology.
2. Containers: each program and data store inside the product, with its technology.
3. Components: the key packages inside the main program, and what each is responsible for. Not every package.

Draw them as Mermaid flowcharts, not its C4 syntax. Then the data that features share, and which feature adds each part. Classes and signatures belong to a feature's design.

### Work Sequence

- First release: the fewest features that give the user the whole flow end to end, however plain. They come first, and the rest are enhancements to them.
- A dependency graph: one node per feature, an arrow from each feature to those it uses, labelled with what it uses. Arrows go from left to right, so what is built first is on the right. Mark the ones built.
- Its legend, per the mermaid skill, also reads one arrow out: "Queue points to Publishing, so Publishing has to be built first".
- The key to the graph, directly under it in the same file and never split from it: a table of Feature, Input and Output, one row per feature in build order, each cell a list as `- one<br>- two`. It is read in a minute: one to three bullets a list, a few words each, naming pages, buttons and results. Rules, edge cases and reasons stay in the feature's requirements.
- Streams, as a table of parallel build sessions: a column per round, left to right in time, a row per session, and a last row, "What the user can do by the end", for each round. Two features share a round only when neither needs the other's code to be built and tested, and they do not rewrite the same code. A feature needed only once both are in use does not hold the other back.
- How many sessions are recommended, and why not one fewer or one more. Name the longest chain of features that have to follow each other, since it sets the fewest rounds.

A dependency names what is needed, such as "the History needs the saved time zone". One that cannot be named is only a preference for an order, and is written as one.

## Decisions

Each section has a decisions file of its own, written with its first decision or assumption. No file gathers them for the whole project. It follows [../decisions-file-format.md](../decisions-file-format.md), with its number prefixed P in place of D. P numbers run on across the sections, so P3 names one decision in the project and never clashes with a feature's D3.

A decision goes in the section it changes, and one that concerns a single feature goes in that feature.

## The Index

`index.md` follows [../index-format.md](../index-format.md), with these in place of its review table:

```markdown
| Section       | Cold review | Agreed     | State                        |
| ------------- | ----------- | ---------- | ---------------------------- |
| Requirements  | 2026-09-17  | 2026-09-17 | 5 findings: 5 fixed          |
| Wireframes    | -           | 2026-09-18 |                              |
| Architecture  | 2026-09-18  | no         | 3 findings: 3 fixed. P4 open |
| Work sequence | no          | no         |                              |

| Feature       | Requirements | Design     | Build      | State              |
| ------------- | ------------ | ---------- | ---------- | ------------------ |
| 1. Connecting | 2026-09-22   | 2026-09-23 | 2026-09-25 | Shipped 2026-09-26 |
| 2. Groups     | no           | no         | no         | Not started        |
```

- Agreed is the day the user agreed to the section. The motivation is agreed with the requirements.
- Features are in the order of the work sequence. A date is when that stage was reviewed.
- Each feature's own index carries its full review table.
- An h2 Outstanding Decisions, above the links to the sections, gathers every open decision of the sections and the features, blocking first: a table of Decision, linked to its heading, Blocking, Holds up and Recommended. With none open, it says so. Its lead-in tells whoever settles or raises a decision to update it in the same edit. A question put to the user only in chat is written as a decision first.

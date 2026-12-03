# Meta Folder Template

The deliverable is a `meta/` folder beside the artefacts being audited. Four files, numbered for reading order. One phase audited, one phase file; a second phase adds a file rather than a section.

```
meta/
├── 1-index.md
├── 2-<phase>-context.md
├── 3-<phase>-context.md      # only when a second phase has been audited
└── 4-context-budget.md
```

## 1-index.md

Entry point. Owns every convention so the phase files can stay short.

- One-line purpose, then a link list: one line per phase file plus the budget file, each with what it shows.
- A line naming what is excluded: system prompt, tool schemas, always-on instruction files, agent output.
- Conventions section: what arrows mean, the colour key, the impact scale.
- Categories section: why the category set is what it is.
- Cross-phase findings: only claims that need more than one phase to see.

Colour key, by category. Pick the palette from the mermaid skill's rules; the mapping below is what each colour must mean.

| Category           | Covers                                                              |
|--------------------|---------------------------------------------------------------------|
| prompt             | the user's own messages. The only nodes with no upstream source      |
| skill              | instruction files loaded by the harness or a skill trigger           |
| reference document | notes-vault documents                                               |
| code               | source files, prefixed with the repo name                           |
| system of record   | live state no document can be trusted for: tickets, git, artefacts   |
| navigation         | file listings, path searches, directory globs                        |
| never opened       | pointed at by something that was read, never opened. Dashed outline  |
| artefact           | the file the phase produced. Terminal node                           |

Impact scale, used in every node label and table row.

| Rating        | Meaning                                                    |
|---------------|------------------------------------------------------------|
| high impact   | changed a decision in the artefact                         |
| medium impact | shaped wording, a test row, or a formatting choice         |
| low impact    | added a detail that could have been inferred               |
| no impact     | changed nothing                                            |
| not read      | pointed at, never opened                                   |

## 2-<phase>-context.md and 3-<phase>-context.md

One file per audited phase. Same shape each time.

- Opening line: what the phase produced, and a pointer to 1-index.md for conventions.
- Cost line: total estimated tokens, then the per-category split, then the per-impact split, with a pointer to 4-context-budget.md.
- Discovery path: one mermaid flowchart. Nodes are sources, labelled with the path, command, or URL actually used plus the impact rating in square brackets. Edges run from a source to what it pointed at, labelled with the pointer that carried the link: refs, imports, grep, version ref, precedent. Terminal node is the artefact. Sources carried in from an earlier phase sit in their own cluster.
- Node labels for notes-tree files, documents and skills alike, carry the full path from the tree root down, starting at the tree root. A bare folder-plus-file label hides which tree and which subtree the source came from, so the lineage cannot be read off the diagram. Code keeps its repo-name prefix instead.
- Colour legend inside the diagram. Mermaid has no native legend, so add a bounded `subgraph LEGEND["Legend"]` holding one node per category the diagram uses, each labelled with the category name and assigned to that category's classDef. Declare it last, leave it unconnected, and list only categories actually present. Colour alone carries no meaning, and a reader on the diagram should not have to open 1-index.md to decode it.
- Arrow legend on the line after the diagram: discovery path, source pointed me at the target.
- Per-source table: `Source | Impact | What it decided`. Every node in the diagram appears once. Source may use the bare file name; the diagram carries the full path.
- Shape notes: three to five bullets on hubs, chain length, dead ends, and anything with no inbound link.

## 4-context-budget.md

The metered accounting, then what to change.

- Method line: what the numbers are, that partial reads are counted at the lines returned, and what is excluded.
- Table: `Category | <phase> | <phase> | Total | Note`, one row per category, total row last.
- Table: `Impact | <phase> | <phase> | Total | Share`.
- Table of the most expensive single reads: `Read | Tokens | Impact | Verdict`. Five rows is enough.
- Blind spots: every gap the script reported, stated as a gap. Never silently omitted.
- Recommendations, in three headed lists, ordered by saving:
  - Prompt improvements: what a future prompt should say to skip work that had to be discovered.
  - Reference data improvements: splits, links, evidence columns, deletions in the notes tree.
  - Skills refinements: what to defer to a reference file, what preflight step would have caught a blocker.

Each recommendation names the cost it removes or the error it prevents. A recommendation with no number and no failure behind it does not go in.

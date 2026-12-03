# Code Review Report Template

The review is a folder of files. 1-index.md is the entry point; each numbered top-level file is one concern. Multi-part sections live in unnumbered sub-folders. Keep every file under 120 lines; split further with its own index if a file grows past that.

Plan the review around the evidence each section needs. Read the diff, then trace the old and new call paths before writing.

## Folder Shape

```
<report_dir>/
  1-index.md                  overview, verdict, what-changed, caller impact, contents list
  2-spec-compliance.md        does the change deliver what the issue/story requires
  3-tests.md                  by production method: diagram, pseudocode, tests, gaps
  4-functional-equivalence.md method-by-method mapping and equivalence check  (refactor only)
  5-pros-and-cons.md          comparison table plus pros and costs             (refactor only)
  6-logging.md                which key branches emit troubleshooting logs, which are silent
  7-open-questions.md         things to confirm before merge
  diagrams/                   class diagrams, sequence diagrams, and the d3 call graph
    1-index.md
    2-class-diagrams.md       old vs new class structure (mermaid)
    3-sequence-diagrams.md    combined call path with alt branches (mermaid)
    call-graph.html           interactive d3 collaborator graph, new on top, old collapsed below
```

Test coverage is a single flat top-level file, 3-tests.md, placed immediately after spec compliance. It is not a folder. If it would exceed 120 lines, split it into a test-coverage/ folder with a 1-index.md and numbered sub-files, but the flat single file is the default.

Folders are unnumbered because IDEs sort folders and files separately; numbering them looks wrong. Files inside a folder keep number prefixes for reading order. Top-level numbered files run 1..N with no gaps. Spec compliance is always file 2 and tests is always file 3; logging and open-questions are always present as the last two files. If the change is a refactor (behaviour-preserving restructure), include functional-equivalence and pros-and-cons between tests and logging; if it is not, omit them and renumber the remaining top-level files so there are no gaps. Note any dropped section in the index contents list.

## 1-index.md

- Title: the issue key and one-line change summary.
- Commit hash, branch, author, date.
- Verdict: one paragraph. Is this behaviour-preserving, or does behaviour change?
- What Changed: the structural delta. Old shape -> new shape. List new/moved/deleted classes.
- Caller Impact: which callers changed and how.
- Report Contents: bulleted links to each sub-file with a one-line description.

## 2-spec-compliance.md

Does the change deliver everything the issue/story requires, and nothing it excludes? This is the first section after the index because a review that skips it can pass a well-built change that does the wrong thing.

- Fetch the issue/story. List every in-scope requirement and every stated exclusion.
- State the overall result first (PASS, PASS WITH COMMENTS, or NEEDS CHANGES) in one line under the summary, before the tables. Scan-first: the reader sees the verdict before the evidence.
- Requirements Check table: one row per in-scope requirement. Columns: #, Requirement, Status (Met / Partial / Missing), Evidence (the class or method that implements it, field names, log levels, sinks), Action. Correct means it matches the spec exactly.
- Open Correctness Findings table: one row per bug or concern found. Columns: #, Finding, Severity (Blocking / Low / etc.), What happens, Fix. Omit the table if there are no findings.
- Flag any out-of-scope addition the spec excludes under an "Out Of Scope Additions" list after the tables.
- If the issue cannot be fetched, say so and mark spec compliance unverified. Do not skip the section.
- Follow the text-generation skill's table rules: no backticks inside cells, pad cells so columns align in edit mode.

## diagrams/ (folder)

An unnumbered folder holding the class diagrams, the sequence diagrams, and the d3 call graph. 1-index.md links the three. Class diagrams first, then sequence diagrams, then the call graph: structure, then behaviour, then the interactive view.

diagrams/2-class-diagrams.md
- Two mermaid collaborator flowcharts: "Old Structure" and "New Structure". One box per affected class, each with a one-line responsibility. Arrows point from a class to the collaborators it calls. Bracketed system suffix on every box.
- Boxes are concrete classes read from source, never method names. Read the class definition and its collaborators before drawing; include every injected collaborator on the path (repositories, factories, helpers), not only the ones the change touched.
- Show the same affected set in both so the split is visible: old boxes collapse into fewer classes, new boxes fan out.

diagrams/3-sequence-diagrams.md
- Pick the single call path that exercises the most collaborators. Trace that path across both old and new.
- One combined mermaid sequenceDiagram, not two. Bracketed system suffix on every participant.
- Read the actual source of every method on the path before drawing. Open the method bodies (parent commit for old, HEAD for new); do not infer participants or calls from the diff alone. The diff shows what changed, not the full call path. Every collaborator the method actually invokes (repositories, factories, helpers) must appear, not just the ones the change touched.
- The mermaid skill owns every syntax and styling rule: theme, participants, arrow labels, solid versus dotted, branch-label characters. Load it and follow it; do not restate its rules here.
- If you cannot name the concrete participant type from the code, keep reading until you can. Never guess or use a method name as a stand-in.
- Put the shared prefix and suffix (the steps common to both paths) outside any branch, so they appear once.
- Where the paths diverge, use an alt block, and label each branch by the condition that selects it.
- Short "What The Diagram Shows" list: the deltas a reader should notice between the branches.

diagrams/call-graph.html
- An interactive d3 force-directed graph. One self-contained HTML file. See [call-graph-template.md](call-graph-template.md) for the exact shape and controls.
- Scope the graph to the collaborators relevant to the review question, not the whole codebase.
- Two graphs in one file: new code on top and expanded, old code below and collapsed, each in its own collapsible section (details/summary).
- Nodes are methods and injected collaborators; edges are calls, labelled with the branch condition where it matters.
- Colour nodes by zone (entry, per-path zones, shared, utility, external) with a legend.
- Build the node and link data from the actual source: the parent commit for the old graph, HEAD for the new graph. Read the method bodies to find every call; do not derive the graph from the diff. Set the cls field on every node to the concrete owning class read from source.

## 4-functional-equivalence.md (refactor only)

Include only when the change is a behaviour-preserving refactor. Omit for features, bug fixes, or any behaviour change.

- Method Mapping table: old location -> new location -> body change (none / renamed / moved).
- Validation or helper mapping table if methods moved between classes.
- "The One Real Behavioural Detail" section: any place where the refactor changed order, branching, or a shared method's shape. Call out relocations and reorderings explicitly, with the reason they are or are not safe.
- Test Coverage Signal: one line on whether new tests track the moved behaviour.

## 5-pros-and-cons.md (refactor only)

Include only when the change is a refactor. A refactor has an old shape and a new shape to weigh against each other; a feature or fix does not.

- One-sentence summary of the trade.
- Comparison table: old versus new on the axes that matter (class size, cognitive load, testability, wiring, etc.).
- Pros Of The New Path: bullets.
- Cons And Costs: bullets. Include seams the split created that are not domain concepts.

## 3-tests.md

A single flat file, immediately after spec compliance. Groups tests by the production method under test, not by test class. Not a folder.

- One-line overall coverage verdict under the file's lead.
- Starts with an "Affected Classes And Changed Members" mermaid collaborator flowchart. One box per affected production class, labelled with the new or changed member(s) it gains and a NEW class marker where the whole class is new. Arrows point from a class to the collaborators it calls.
- One `##` heading per affected production class.
- One `###` subheading per new or changed method on that class.
- Under each method, in order: a pseudocode block (```text) of the logic under test, then the tests that exercise it as bullets (grouped by unit / DB / func where relevant), then a Gaps callout.
- Pseudocode is the logic the tests assert against, read from source, not copied Java. Keep it to the branches and calls that matter.
- Prefix each pseudocode branch line with a coverage marker after the indentation, before the statement: [y] covered directly, [n] not covered, [i] indirect or incidental. The method-signature line takes no marker. Put the marker after the leading whitespace so nesting still reads. State the legend once under the file's lead.
- The [n] and [i] markers must line up with the Gaps callouts. Every [n] branch is a gap; do not mark a branch [y] when only a sibling branch on the same line is tested (e.g. empty tested but the boundary is not).
- Only if the file would exceed 120 lines, split into a test-coverage/ folder with 1-index.md (verdict, links, gaps summary) plus numbered sub-files (2-tests.md by method, optional 3-tests-by-class.md). The flat single file is the default.

## 6-logging.md

Can someone troubleshoot this code path from logs alone? Judge the resulting state, not the diff.

- Inventory table: every log statement reachable from the changed code, its level and its class.
- Branch-coverage table per code path: one row per key branch, a logs-yes/no column, and a note. Key branches are routing decisions, each outcome of a conditional, error/exception paths, and state changes (an id stripped, a flag flipped, an external write).
- Check exception handling explicitly. If an endpoint or method has no try/catch, an uncaught exception becomes a framework 500 with a generic stack trace and no domain context (no batch size, no marker, no which-branch). State this in the verdict: 500s are logged by the framework but not usefully.
- Suggestions, prioritised: a ranked list of the log lines worth adding, ordered by triage value for this change, not source order. Each item: level, placement (the class where the data exists, not always the entry point), content (counts and identifiers only), and why. Merge any suggestion that is a subset of another; do not list the same information twice.
- Placement rule: a summary that needs data from two sources (e.g. a current-versus-fallback split) belongs in the layer where both are visible, usually the service, not the endpoint that sees only the merged result.
- Data rule: state once that customer-identifying values (hashes, ids, names) must never be logged; counts and non-PII markers are enough.
- Skip the section only for a change with no branching and no error handling. Say so in the index rather than dropping it silently.

## 7-open-questions.md

- Bulleted list. Each item is one thing to confirm before merge.
- Items: ordering changes, dropped annotations, package-move fallout, test-wiring parity, anything the equivalence check left open. Spec compliance has its own section (file 2) and is not repeated here.

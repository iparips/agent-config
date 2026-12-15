---
created: 2026-12-15
updated: 2026-12-15
---

# Decisions: Trimming The Sdd Route (Design)

D1 and D2 are in [../1-requirements/3-decisions.md](../1-requirements/3-decisions.md). The design prompt left these to the design session, which closed all three.

## Decisions

### D3: What does a build read when its design was skipped? [resolved 2026-12-15]

One term, the build spec: the design, or the requirements and acceptance criteria where the design was skipped. Each file that names the design today names the build spec instead. Closed by the design session, per the design prompt.

build-workflow.md step 2 says "Follow the design's build order", and the review session's Self-Review treats "the requirements and design docs" as the spec. With no design, the build has no order and its review checks against a missing file.

Scenario: the mermaid trigger request, design skipped, reaches its build.

- One term: the build takes the requirements' In Scope list as its order, and its review reads the requirements as its spec. Each owning file changes one phrase.
- A stub design: sizing writes a short design holding the requirements' list as its build order, so no workflow changes. The user reads a design that restates the requirements.
- Two paths: every workflow step that reads the design gains a "where the design was skipped" branch.

| Option      | Cost                                                                          |
|-------------|-------------------------------------------------------------------------------|
| One term    | One glossary line, and a reader of each file looks the term up once           |
| Stub design | A document written to be skipped, and the index can no longer say skipped     |
| Two paths   | Every workflow reads twice as long, and each branch drifts from its twin      |

### D4: Where does the size scale live, with SKILL.md at its line limit? [resolved 2026-12-15]

In a reference file of its own, references/feature-size.md, which the glossary links. Closed by the design session.

SKILL.md is 119 lines and the text-generation skill caps a file at 120. The glossary's Simple feature bullet holds the list today, and the small threshold needs a second column.

Scenario: a requirements session reaches sizing.

- Own file: step 6 sends it to a four-row table, Simple and Small side by side, read once.
- In the glossary: the table sits in SKILL.md, which passes 120 lines and needs a split first.

| Option          | Cost                                                        |
|-----------------|-------------------------------------------------------------|
| Own file        | One more file to open at sizing                             |
| In the glossary | A SKILL.md split, its own piece of work, before this build  |

### D5: Where does a design-less build's parked review finding go? [resolved 2026-12-15]

To the build spec's decisions file, 1-requirements/decisions.md where the design was skipped. Closed by the design session.

Review A Stage step 2 parks a build finding in 2-design/decisions.md. A skipped design wrote no such file.

Scenario: the review of the mermaid trigger build finds a choice only the user can make.

- The build spec's file: the decision lands in 1-requirements/decisions.md, numbered after the requirements' own.
- 2-design/decisions.md: a decisions file appears in a stage the index marks skipped.

| Option                | Cost                                                     |
|-----------------------|----------------------------------------------------------|
| Build spec's file     | None beyond the term D3 already adds                     |
| 2-design/decisions.md | A skipped stage holding a file, which reads as half done |

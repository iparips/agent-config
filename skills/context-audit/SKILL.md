---
name: context-audit
description: >
  Meter what a session pulled into context, rate each source by its impact on the artefact
  produced, and write a meta folder holding the discovery graph, the token budget, and
  recommendations for prompts, reference data, and skills. Runs from the session transcript,
  so the numbers are measured rather than recalled. Use when the user says "context audit",
  "audit the context", "what did you read", "which references paid off", "context budget",
  "where did the tokens go", or asks how to stop overloading context. Runs only when asked.
---

# Context Audit

Read [references/meta-folder-template.md](references/meta-folder-template.md) first. It defines the deliverable; use it as the plan for what to measure and what to write.

The audit is retrospective and read-only. It never edits the artefacts it audits.

## Dependencies

Composed with these, each loaded where a step names it. The skill restates none of their rules.

- text-generation - the meta folder's files.
- mermaid - the discovery graph.

## Inputs

- `artefact_dir` - directory holding the artefacts under audit. The `meta/` folder is written inside it.
- `phase` - short name for the phase being audited, used in the phase file name, e.g. `requirements`, `design`.
- `sessions` (optional) - transcript paths, when the phase did not happen in the current session.
- `since` (optional) - ISO timestamp marking the start of the phase.

If `artefact_dir` or `phase` are missing, stop and ask.

## Workflows

### Audit a phase

Triggers: "context audit", "audit the context", "what did you read", "which references paid off", "context budget", "where did the tokens go".

1. Run the metering script and keep its output as the source of truth for bytes and totals:

```bash
python3 <skill_dir>/scripts/context_audit.py --cwd <workspace> [--since <stamp>] [--session <path> ...]
```

2. Correct the script's category guesses. It classifies shell commands by pattern, so a compound command lands in one bucket when its output spanned two. Re-bucket from the command you actually ran.
3. Rate every row against the template's impact scale. This is the judgement the script cannot make, and it is the point of the audit.
4. Reconstruct the discovery path from the transcript order: which source named the next one, and through what pointer. Only draw an edge you actually followed.
5. Add the sources that were pointed at and never opened. They cost nothing and they are the cheapest signal about the reference tree.
6. Write the `meta/` files per the template.

### Refresh an audit

Triggers: "refresh the audit", "re-run the context audit", "update the context budget", a second phase completing on a story that already has a `meta/` folder.

1. Re-run the script with `--all-sessions`, or with the session paths covering the new phase.
2. Add a phase file. Never fold a second phase into an existing phase file.
3. Update `1-index.md` links and `4-context-budget.md` totals. Preserve the `created` stamps.

## Rules

1. Measure, do not recall. When a transcript is available, hand estimates are not acceptable: they undercount shell output badly. State it when a transcript was unavailable.
2. Run the audit at the end of the phase, before the session compacts. Compaction drops the tool results the script reads from, and it cannot be recovered.
3. Report every blind spot the script prints, as a gap rather than an omission: skill bodies measured on disk, attachment records, sub-agent reads, unattributed results, compaction, and single-session coverage when the phase spanned more.
4. Include the cost of the audit itself in the budget.
5. Recommendations must name a cost removed or an error prevented. Drop any that cannot.
6. Rate impact against the artefact that shipped, not against how interesting the read was. A source that confirmed something already known rates no impact even when it was worth checking.
7. Load the text-generation skill before writing the files, and the mermaid skill before drawing the graph. The discovery graph is a flowchart.

---
created: 2026-12-03
updated: 2026-12-03
---

# Decisions

## Requirements

### Decisions

### D1: Where do the work-shaped rules go? [resolved 2026-12-03]

Removed from this repo entirely. The user: work-shaped rules have no place in the public config. Feature gates, flags, rollout ordering, logger privacy and the issue-tracker host are gone from sdd, code-review and code-generation, and gating.md is deleted.

### D2: Should context-audit stay mandatory after every design? [resolved 2026-12-03]

No. The user: it is optional and invoked manually. sdd no longer calls it, and its description says it runs only when asked.

### D3: Does transcribe-music join the public repo? [resolved 2026-12-03]

Yes. The user: it can join. It holds no private material.

### D4: Which call-graph layout is right? [resolved 2026-12-03]

The d3 call graph in a code review: new on top and expanded, old collapsed below. The user: the new graph is what the reviewer reads first. report-template.md now matches call-graph-template.md.

### Assumptions

- An Opus-class model reads files before editing them, traces from source rather than memory, and asks when a required input is missing. If a slimmed skill shows it doesn't, that rule goes back in.
- The output of each skill is unchanged by slimming. If a check in 4-acceptance-criteria.md shows a change in look, the cut removed a preference and is reverted.

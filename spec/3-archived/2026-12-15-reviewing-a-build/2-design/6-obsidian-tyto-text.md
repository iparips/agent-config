---
created: 2026-12-15
updated: 2026-12-15
---

# obsidian-tyto Edits

The build edits a second repo: obsidian-tyto, checked out beside agent-config. Three edits to its AGENTS.md, pasted as written. Its suppression rule stays where it is, and the new row points at it rather than moving it.

## Skill Inputs Row

The table at lines 35 to 38, replaced whole so the columns stay padded:

```markdown
| Skill       | Variable                  | Value                                                  |
| ----------- | ------------------------- | ------------------------------------------------------ |
| sdd         | work_dir                  | docs/spec                                              |
| sdd         | sdd.work_lifecycle_stages | 1-upcoming, 2-active, 3-archived                       |
| code-review | code-review.review_rules  | AGENTS.md § No Suppression Without The User's Decision |
```

## Review Tooling Heading

A new h2 directly after the Build section, before No Suppression Without The User's Decision. It names commands the Build section already explains, so it adds no explanation of its own:

```markdown
## Review Tooling

- Gate: `bun run verify`, which a build passes before it is handed to its review
- Health report: `bun run report`, into reports/
```

## Stale Line

Line 118, "the self-review lists every suppression" replaced with "the build review lists every suppression". The rest of the line stays.

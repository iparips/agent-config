# Index Format

A feature's `index.md`: its title, a `## Status` section, a one-line summary, then a link to each file with a one-line description. Frontmatter carries `created` and `updated` dates.

## Status

The first section under the title, so a spec's state shows without opening anything else. It holds the state line, then, for a feature, the review table. An idea's index follows [idea-format.md](idea-format.md) instead.

```markdown
## Status

Shipped 2026-12-16.

| Stage        | Reviewed   | Findings                       |
| ------------ | ---------- | ------------------------------ |
| Requirements | 2026-12-10 | 4: 3 fixed, 1 parked (D7)      |
| Design       | no         |                                |
| Build        | no         |                                |
```

## The State Line

One line, rewritten whenever the folder moves between lifecycle stages:

- `Active.` - in the active stage
- `Parked: <reason>.` - moved to the ideas stage part-built
- `Shipped <date>.` - archived after its build merged; add the commit where the build ends in one
- `Dropped <date>: <reason>.` - archived without shipping; the reason says why in one sentence, and names the spec that superseded it where one did

## The Review Table

- Every stage gets a row from the moment the spec is created, so a `no` shows what is still owed.
- A review updates its row whenever it runs or a finding changes outcome, per [review-notes-format.md](review-notes-format.md). The index links each review file like any other.
- A design the user agreed to skip reads `skipped` under Reviewed, with the reason under Findings, so it never reads as owed. No other stage is skipped.
- A project's index has a table of its own, per [project/project-format.md](project/project-format.md) § The Index.
- An older spec with sub-specs reads `per sub-spec` under Reviewed for the stages its sub-specs hold, and each sub-spec's own index carries their rows.

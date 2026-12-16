# Idea Format

An idea's `index.md`, in its folder in the ideas stage, named per [artifacts-directory.md](artifacts-directory.md). It is the idea's only file until research or sketches join it, which Implementation Details then links.

## Template

```markdown
---
created: 2026-12-16
updated: 2026-12-16
---

# <Idea Title>

Classification - Triage

## Status

| Stage        | Status      |
| ------------ | ----------- |
| Discovery    | Not started |
| Requirements | Not started |
| Design       | Not started |
| Build        | Not started |

## What

- Rough detail on what the opportunity is, and what the output will be

## Audience

- Who will benefit from it
- Who has asked for it. For interview findings, the teams that raised it

## Impact

- The benefit, who it affects, and who it may affect negatively
- For interview findings, the costs quoted from the synthesis

## Effort

- A rough estimate of the effort to implement it

## Implementation Details
```

## Classification

One of Triage, Now, Next, Later, Won't do or Done, on the line under the title. Only the user changes it.

- Triage - a new idea, not yet ranked. Every idea starts here unless the user names another classification.
- Now, Next, Later - ranked by the user. The folder stays in the ideas stage.
- Won't do - archived without being built.
- Done - archived once built.

## Status

The table tracks how far the idea got, each row `Not started`, `In progress` or `Done`. Discovery is the research and sketches Implementation Details links. Update a row when its work starts or ends.

An archived idea carries a line above the table, giving the date and why:

- Won't do: `Archived <date>: <reason>.`
- Done: `Archived <date>: built in <spec folder name>.`

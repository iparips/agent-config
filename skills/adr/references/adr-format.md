# ADR Format

The shape of one record: where it lives, its name, its heading, its status and its sections.

## Name And Heading

- A record lives in `<adr_dir>`, resolved per the SKILL.md Preflight.
- Its file name is `YYYY-MM-DD-<slug>.md`, dated the day the record is written. The slug is a few lowercase hyphenated words naming the decision.
- Records that share a date take `a`, `b`, `c` after it, in the order they were written: `2026-12-16a-<slug>.md`, `2026-12-16b-<slug>.md`. A lone record takes none, so the second record of a day letters the first, and every link to it is updated, the index's included.
- The file name carries no number: the number lives in the heading.
- The heading is `# ADR <n>: <Title>`, where n is one more than the highest number among the headings in `<adr_dir>`, or 1 for the first record.

## Skeleton

```markdown
# ADR <n>: <Title>

<One or two sentences: what this record decides, and the issue or pull request that raised it.>

## Status

<Draft, Ready for Review, Decided or Rejected>

## Problem Statement

<What goes wrong, how and why. h3 subsections where the mechanism needs them.>

## Option Selection Criteria

1. <A criterion every option is judged against>

## Options

### 1. <Option Name>

<Diagram, when applicable>

<What the option does.>

- Pro: <measured against a criterion>
- Con: <measured against a criterion>

## Preferred Option

<The option, the criteria it meets and misses, why the others lose, then any follow-up.>

## References

- <Issue, pull request, doc or link, one per bullet>

## Key Concepts

<Optional: the terms a reader needs before the problem statement.>
```

## Sections

Status
- One of four states, on a line of its own: Draft, then Ready for Review, then Decided or Rejected.
- A new record starts as Draft. Moving it on is the user's call, never a side effect of an edit.

Problem Statement
- Explain the mechanism, not only the symptom: what exactly goes wrong, and why.
- Give measurements where they exist, with what produced them, such as the engine or the machine.
- Write for a reader who knows none of the history: no "the bug from last week", no unexplained term.

Option Selection Criteria
- A numbered list, so options and the preferred option cite a criterion by its number.

Options
- Numbered h3 headings, so the preferred option names one by its number.
- A diagram where the option changes structure or flow. Skip it for an option a sentence describes.
- Each pro and con is measured against the selection criteria, with a number where one exists.

Preferred Option
- Names the option, the criteria it meets and the criteria it misses, and why the miss is acceptable.
- Says in a sentence why each other option loses.
- A follow-up the decision defers goes last, with the evidence that would trigger it.

References
- Issues, pull requests, docs and outside links the record draws on. Name a branch or a spec folder where a document is not yet on the main branch.

Key Concepts
- Optional. Include it only when a reader would stall on a term before the problem statement explains it.

## Written To Last

A record outlives the moment it was written. It never says "as built", "today", "currently" or "now". It names the pull request, the engine or the version instead: "RegExp in Node 22", not "the current engine".

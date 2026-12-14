# Artifacts Directory

The tree a repo produces when its `## Skill Inputs` table sets `sdd.work_lifecycle_stages` to `1-upcoming, 2-active, 3-archived` and sets no categories. A repo that sets neither row gets spec folders directly under `<work_dir>`.

```text
<work_dir>/
├── 1-upcoming/                       # Ideas for the future, only when the user says so
│   └── 2026-12-03-short-slug/        # Contents per Inside A Spec Folder below
├── 2-active/                         # Specs in flight
│   ├── 2026-09-17a-short-slug/
│   └── 2026-09-17b-other-slug/
└── 3-archived/                       # Shipped or abandoned
    └── 2026-08-06-short-slug/
```

Stage folders are numbered because they are a sequence a spec moves through. Spec folders are date-prefixed, never numbered, per ../SKILL.md § Rules.

## Inside A Spec Folder

```text
2026-09-17a-short-slug/
├── index.md                    # Links every file; review status table
├── 1-requirements/
│   ├── prompt.md               # Only where requirements were handed to a session
│   ├── requirements.md
│   ├── decisions.md            # D1, D2, ...
│   ├── acceptance-criteria.md
│   └── review.md
├── 2-design/
│   ├── prompt.md               # Complex features only
│   ├── design.md               # Or design/ once past the file limit
│   ├── unit-tests.md           # Where broken out of the design
│   ├── tasks.md                # Where the build order is broken out
│   ├── decisions.md            # Numbering runs on from requirements
│   └── review.md
└── 3-build/
    ├── prompt.md               # Complex features only
    ├── test-coverage.md        # Written by the build's self-review
    ├── pr-description.md
    └── review.md
```

All three stage folders exist from the moment the spec is made, so a file is never written at the top level and moved later. Files inside a stage folder carry no number: the stage folder already says where they sit in the sequence.

A file past the text-generation skill's limit splits into a folder beside it, per its Splitting Convention: `2-design/design/1-index.md`, `2-design/design/2-interfaces.md`. Monitoring notes get their own file in `3-build/` rather than bloating the design doc.

## Categories

Where `sdd.work_categories` is set, a category folder sits between the stage and the spec folder. Which category a piece of work belongs to is judgement no table row carries: pick the one the user's words point at, and ask when the choice is ambiguous.

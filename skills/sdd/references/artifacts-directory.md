# Artifacts Directory

The tree a repo produces when its `## Skill Inputs` table sets `sdd.work_lifecycle_stages` to `1-upcoming, 2-active, 3-archived` and sets no categories. A repo that sets neither row gets spec folders directly under `<work_dir>`.

```text
<work_dir>/
├── 1-upcoming/                       # Ideas for the future, only when the user says so
│   └── 2026-12-03-short-slug/        # Contents per ../SKILL.md § Rules
├── 2-active/                         # Specs in flight
│   ├── 2026-09-17a-short-slug/
│   └── 2026-09-17b-other-slug/
└── 3-archived/                       # Shipped or abandoned
    └── 2026-08-06-short-slug/
```

Stage folders are numbered because they are a sequence a spec moves through. Spec folders are date-prefixed, never numbered, per ../SKILL.md § Rules.

## Numbering

`../SKILL.md` § Rules owns the files a spec folder holds and the prefix each one takes. Sub-topics of one file use a sub-directory named for the file without its prefix, per the text-generation skill's Splitting Convention: `design/1-index.md`, `design/2-attempted-solutions.md`. Monitoring notes get their own file rather than bloating the design doc.

## Categories

Where `sdd.work_categories` is set, a category folder sits between the stage and the spec folder. Which category a piece of work belongs to is judgement no table row carries: pick the one the user's words point at, and ask when the choice is ambiguous.

# A Categorised Artifacts Directory

One worked example of a categorised tree, not the only shape a tree can have.
This is what a repo produces when its `## Skill Inputs` table sets
`sdd.work_lifecycle_stages` to `Active` and `sdd.work_categories` to `Changes,
Investigations, Reviews, Discovery`. A repo that sets neither row gets spec
folders directly under `<work_dir>`, and nothing below applies to it.

The Category Selection section does apply wherever categories are set, whatever
they are named: which category a piece of work belongs to is judgement no table
row can carry.

```
<work_dir>/
├── Active/                          # The lifecycle stage, holding in-flight work
│   ├── Changes/                     # Ilya's own implementation work (SDD: requirements + design + tasks)
│   │   └── PROJ-1234-short-slug/    # Contents per ../SKILL.md § Rules
│   ├── Investigations/              # Exploratory notes not tied to a shipped change
│   │   └── PROJ-1234-short-slug/
│   ├── Reviews/                     # Code/PR reviews of other people's branches
│   │   └── PROJ-1235-short-slug/
│   │       ├── story.md
│   │       └── pr-review.md
│   └── Discovery/                   # Candidate work with no story yet; one flat file per item
│       └── 2026-08-06-short-slug.md
```

## Naming

Story directory: `<ISSUE-KEY>-<short-slug>`. Slug is at most 4 lowercase
hyphen-separated words summarising the story (e.g. `PROJ-1234-unsupported-fields`).

Discovery file: `YYYY-MM-DD-<short-slug>.md`, where the date is the day the item was
created and matches the `created` frontmatter value. No issue key, because the item
exists before a story does. Never rename the prefix on a later edit; advance
`updated` in the frontmatter instead.

## Numbering

`../SKILL.md` § Rules owns the files a spec folder holds and the prefix each one
takes. Two additions for a story folder:

Sub-topics of one file use a sub-directory with an index: `3-testing/1-index.md`,
`3-testing/2-attempted-solutions.md`. Monitoring notes get their own file
rather than bloating the design doc.

The naming rule in Rules does not apply in this tree. A story folder is named by
issue key rather than date-prefixed: the key already identifies it, and the
tracker holds when the work started.

## Category Selection

Pick the subdirectory before creating the story folder:

- `Active/Changes/` - Ilya's own implementation work that will produce code. Default
  for SDD "fetch requirements / draft design / create tasks" flows unless the user
  signals otherwise.
- `Active/Investigations/` - Use when the user says "investigation", "investigate",
  "explore", "look into", "spike", or otherwise indicates the output is notes rather
  than a shipped change.
- `Active/Reviews/` - Use only when reviewing someone else's branch / PR / spec. The
  `code-review` skill owns the layout under this directory.
- `Active/Discovery/` - Use for a candidate piece of work that has no tracked story
  yet: a defect found while tracing something else, a fix worth doing that nobody has
  scheduled, a question that may or may not become a change.

When ambiguous, ask the user which category before creating the directory.

## Discovery Files

One flat file per item, not a directory. Numbering does not apply.

Content follows [requirements-file-format.md](requirements-file-format.md), because the point of a Discovery
item is to be story-shaped enough to promote without a rewrite. Two additions:

- A `status` line in the frontmatter, carrying the item's own lifecycle. Seen values:
  `open, needs a story`, `open, needs one confirming read`, `closed, not proceeding`. A
  Discovery item can die without ever becoming a story, and the status is where that
  is recorded.
- A Background section before Motivation, three to five bullets, orienting a reader
  who has never seen the problem. A story inherits that context from its tracker issue
  and its sibling artefacts; a Discovery file has neither.

On promotion to a story, move the content into the requirements file of a new
`<Category>/<ISSUE-KEY>-<short-slug>/` folder and delete the Discovery file. Do
not leave both.
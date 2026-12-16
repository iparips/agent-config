# Artifacts Directory

The tree a repo produces when its `## Skill Inputs` table sets `sdd.work_lifecycle_stages` to `1-ideas, 2-active, 3-archived` and sets no categories. A repo that sets neither row gets spec folders directly under `<work_dir>`.

```text
<work_dir>/
├── 1-ideas/                          # Ideas for the future, only when the user says so
│   └── 2026-12-03-idea-short-slug/
├── 2-active/                         # Specs in flight
│   ├── 2026-09-17a-short-slug/
│   └── 2026-09-17b-other-slug/
└── 3-archived/                       # Shipped or abandoned
    ├── 2026-08-06-short-slug/        # A shipped or dropped spec
    └── 2026-07-30-idea-short-slug/   # A dropped idea
```

## Where A Spec Goes

- A new spec goes into the second stage in `sdd.work_lifecycle_stages`, `2-active` above, since a request to spec something is for now.
- The first stage, `1-ideas`, holds what the user names as an idea for the future, per [idea-format.md](idea-format.md), and any spec they park, however far its documents got.
- Where the row lists a single stage, use it.
- Moving a spec between stages is the user's call, never a side effect of writing to it. The move rewrites the state line in its `index.md`, per [index-format.md](index-format.md) § Status.

A spec folder's name:

- `YYYY-MM-DD-<slug>`, dated from when work started.
- A second spec begun the same day takes a letter, `2026-09-17a-`, `2026-09-17b-`; a lone one takes none.
- Never number one, since shipping order is unknown when the folder is made. Cite a spec by its name.
- An idea takes `idea-` before its slug, `2026-12-03-idea-short-slug`, and keeps it when archived, so archived ideas stand apart from archived specs. Promoting an idea to a spec drops the prefix.

## Finding The Spec Being Worked On

When a workflow needs the spec folder being worked on and the user gave no path:

1. Where the git branch carries an issue key (`PROJ-1234-unsupported-fields` -> `PROJ-1234`), search the spec root for a folder whose name contains it.
2. Otherwise take the spec folders in the second lifecycle stage, or in the spec root where the repo declares no stages.
3. One match: use it. None or several: list what was found and ask.

## Inside A Spec Folder

- One folder per feature under the spec root, holding `index.md` and its stage folders, and nothing else at its top level.
- `index.md` links each file and carries the `## Status` section, per [index-format.md](index-format.md).
- The text-generation skill's Numbering rules decide which files and folders take a number. This skill adds only the order, and what a spec does when it changes.
- Stages run requirements, design, build. Within a stage: the prompt, then the stage's artefact, then the files supporting it, then decisions, then the review last.
- A file that joins a folder takes its logical place, and the entries after it renumber. Repoint every link in the same change, and settle a stage's file set when the stage starts so that renames stay rare.

A spec whose stages each hold every file:

```text
2026-09-17a-short-slug/
├── index.md                      # Status; links every file
├── 1-requirements/
│   ├── 1-requirements.md
│   ├── 2-acceptance-criteria.md
│   ├── 3-decisions.md            # D1, D2, ...
│   └── 4-review.md
├── 2-design/
│   ├── 1-prompt.md               # Complex features only
│   ├── 2-design.md
│   ├── 3-unit-tests.md           # Where broken out of the design
│   ├── 4-tasks.md                # Where the build order is broken out
│   ├── 5-decisions.md            # Numbering runs on from requirements
│   └── 6-review.md
└── 3-build/
    ├── 1-prompt.md               # Complex features only
    ├── 2-review-prompt.md        # Starts the build's review session
    ├── 3-test-coverage.md        # Written by the build's review session
    ├── 4-pr-description.md
    └── 5-review.md               # Handoff to Review, then the Build Review
```

Numbers follow the files a stage holds. A simple feature's design stage with no prompt and the tests inline holds `1-design.md`, `2-decisions.md` and `3-review.md`. At the build's handover its stage holds its prompts and `review.md` carrying the Handoff to Review. The test coverage joins at the review and the PR description later, each renumbering the files after it.

All three stage folders exist from the moment the spec is made, or the requirements and sub-specs folders where it has sub-specs, so a file is never written at the top level and moved later.

## A Split File

A file past the text-generation skill's limit splits per its Splitting Convention, as `unit-tests/` has here. An artefact named after its own stage is the one exception, the design in the design stage or the requirements in the requirements stage:

```text
2-design/
├── 1-prompt.md
├── 2-design.md                   # Goal and approach; links the topic files
├── 3-interfaces.md
├── 4-data-flow.md
├── 5-tasks.md
├── 6-decisions.md
├── 7-review.md
└── unit-tests/
    ├── 1-index.md
    ├── 2-new-classes.md
    └── 3-changed-methods.md
```

Such an artefact never becomes a folder repeating its stage's name, as `2-design/design/` would, nor several `design-<topic>.md` files side by side. Its topic files sit in the stage folder itself, in the artefact's place: the first keeps the artefact's name, holds what the unsplit file opened with and links the rest, and the stage's later files renumber after them. Monitoring notes get their own file in the build stage rather than bloating the design doc.

## Sub-specs

- One feature per spec. A feature that grows sub-features keeps `1-requirements/` and replaces its design and build folders with `2-sub-specs/`, each sub-spec a folder with its own `index.md` and the stage folders it needs.
- Sub-specs are numbered in the order planned when the spec splits, and keep those numbers if they ship in another order.
- A sub-spec numbers only the stage folders it has: one holding design and build has `1-design/` and `2-build/`.

```text
2026-09-17a-short-slug/
├── index.md
├── 1-requirements/
└── 2-sub-specs/
    ├── 1-report-setup/           # In the order planned at the split
    │   ├── index.md
    │   ├── 1-design/
    │   └── 2-build/
    └── 2-engine/
        ├── index.md
        ├── 1-design/
        └── 2-build/
```

## Categories

Where `sdd.work_categories` is set, a category folder sits between the stage and the spec folder. Which category a piece of work belongs to is judgement no table row carries: pick the one the user's words point at, and ask when the choice is ambiguous.

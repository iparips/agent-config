# Docs Layout Format

The shape of a repo's documentation. Three audiences each get one entry file at the root, and every page they reach sits under docs/ in a numbered, indexed folder.

## Tree

```text
README.md                    # users: what it is, getting started, risks
CONTRIBUTING.md              # contributors: setup, commands, conventions, developer docs index
AGENTS.md                    # agents: working rules, where things are, Skill Inputs
CLAUDE.md -> AGENTS.md       # symlink, never a second file
LICENSE.md
docs/
├── user/
│   ├── 1-index.md
│   └── 2-<task>.md ...      # one page per task or topic, in reading order
├── developer/
│   ├── 1-building-and-installing.md
│   ├── 2-releasing.md
│   ├── 3-<topic>.md ...     # single-page topics
│   ├── architecture/
│   │   ├── 1-overview.md
│   │   ├── 2-vocabulary.md
│   │   ├── 3-<subsystem>.md ...
│   │   └── ADRs/            # owned by the adr skill
│   ├── evals/               # optional, 1-index.md + pages
│   └── manual-testing/      # optional, 1-index.md + pages
├── release-notes/           # optional
│   └── <version>.md
└── spec/                    # owned by the sdd skill
```

Folders under developer/ are bare because numbered files sit beside them, per the text-generation skill's Numbering rules. A developer topic is a single page until it passes the file limit, then it becomes a folder by the splitting convention.

## README.md

For someone deciding whether to use the project, and then using it.

- Lead: what it is in one or two sentences, with a warning callout for alpha status or real risk.
- Sections, in order: What It Does, Getting Started, It Can Get It Wrong (or the project's risks), What It Does Not Do, What Leaves Your Machine (any data sent elsewhere), User Guide, Contributing.
- User Guide lists every docs/user page except the index, each with its one-line description.
- Contributing is one or two lines pointing at CONTRIBUTING.md and docs/spec.
- Links into docs/ use absolute repo-host URLs where the README is also rendered off the host, such as a plugin store or package registry. Relative links otherwise.

## CONTRIBUTING.md

For a human changing the code. Holds what a contributor needs before their first commit, and indexes the rest.

- Sections, in order: Prerequisites, Setup, Day to Day, Developer Docs, Code Conventions, Package Layout, Tests, Code Review.
- Day to Day is one code block of the handful of commands used daily, with the gate command named.
- Developer Docs lists every docs/developer page and folder index, each with its one-line description, then docs/spec with its stages.
- Code Conventions links the general rules in agent-config (code-generation, code-unit-tests) and lists only what this repo adds.
- Package Layout points at architecture/1-overview.md as its owner and restates only the few rules checkable from a path.
- Code Review holds the repo's own review rules, the ones AGENTS.md's repo_review_rules row names.

## AGENTS.md

For an agent working in the checkout. Holds rules an agent follows and pointers, never the content of another doc.

- Lead: what the project is in two or three sentences.
- Sections, in order: Branching (with an In CI subsection where CI runs an agent), Where Things Are, Skill Inputs, Code Rules, Build, Review Tooling, then any repo-specific hazards as their own sections.
- Where Things Are lists the architecture overview, the vocabulary page, CONTRIBUTING.md, the README, the user index and any optional section's index, each with what to read it for.
- Skill Inputs carries the work_dir and stage rows for sdd, adr_dir for adr, and repo_review_rules pointing at CONTRIBUTING.md § Code Review.
- Code Rules points at CONTRIBUTING.md's sections rather than repeating them.
- Review Tooling names the Gate: the one command a build passes before review.
- A hazard section states a rule the agent was bitten by, with the reason, such as never committing a transcript.

## docs/user

Task-oriented pages for users, numbered in the order a new user needs them.

- 1-index.md says where installing lives (the README), then lists each page with its one-line description.
- Typical pages: using it, configuring or extending it, settings, limits and privacy, troubleshooting.
- A page's one-line description is identical in the index and in the README's User Guide.

## docs/developer

Pages a contributor reads on demand, numbered in the order they are usually needed: building first, releasing second.

- Each folder has a 1-index.md listing its pages, except architecture, whose index is 1-overview.md.
- An index may link the spec that explains why its subject is built as it is.

### architecture

- 1-overview.md indexes the folder and its ADRs, and owns the rules across packages: a package table (package, what it owns, what it depends on) and a dependency diagram.
- 2-vocabulary.md holds the words the codebase settles on. AGENTS.md tells agents to read it before naming anything.
- One page per subsystem, each holding a diagram and the boundaries a reader cannot grep. Detail the source states plainly stays in the source.
- ADRs/ sits here, and AGENTS.md's adr_dir row names it.

### Optional sections

- evals/: how the suite runs, writing a case, investigating a failure.
- manual-testing/: scenarios each drawn from a real failure, each with setup, steps and an observable check.

## docs/release-notes

One `<version>.md` per release, used as the release's notes file.

- h1 is the bare version. Sections Fixed, Changed, Added, each present only when it has entries.
- Each bullet is written for a user: what now happens, then what happened before.

## docs/spec

Owned by the sdd skill. Every feature's requirements and design, in the stages AGENTS.md's Skill Inputs rows name. Docs describe current behaviour; a spec holds why it was built that way, and docs link to it rather than restating it.

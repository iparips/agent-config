---
name: manage-skill
description: >
  Create or update an authored skill in a skills root or a repo's own skills. Use
  when the user asks to "add a skill", "create a skill", "update a skill", "edit a
  skill", or "tidy up a skill". Also covers publishing skills to agent harnesses -
  "sync skills", "relink skills", "publish skills", "run the installer" -
  auditing the tree for drift - "audit the skills", "review the skills for drift",
  "prune the skills", "are any skills stale", "can anything be cut from the skills" -
  installing a third-party skill from a registry, and making a repo-local skill visible
  to Claude Code - "add a repo-specific skill", "this skill is not available in this
  repo", "the repo's skill is not loading". Enforces the canonical SKILL.md structure
  agreed with Ilya. A newly created skill is invisible to every harness until the
  installer runs, so creation is not done until it has.
---

# Manage Skill

A skill is a reusable instruction set the agent loads for a task category. Authored skills live in a version-controlled config repo and are symlinked into each agent harness, so one copy serves Claude Code, Rovo, and Codex alike.

## Glossary

- Skills root - the `skills/` directory of an agent config repo. There are two: a work root and a personal root. Resolve them as described under Rules; never hardcode from memory.
- Work root - holds skills that drive an employer's internal systems, kept in that job's private config.
- Personal root - the public personal config. Holds skills with no employer-specific or private reference: generic writing, diagramming, coding and review skills.
- Harness skill dir - a directory an agent harness scans for skills: `~/.claude/skills`, `~/.rovo/skills`, `~/.codex/skills`. Each holds a mix of per-skill symlinks into both skills roots and the harness's own real directories. SKILL.md is a shared standard, so one skill directory serves all three.
- Installer - `install` at the root of each config repo, symlinking each directory in its skills root into the harness skill dirs. The work config's installer calls the personal one with its own paths. Idempotent. Prunes links whose source skill is gone, keying off the source root, so the two runs never disturb each other.
- External skill - a skill installed from a registry rather than authored here. Lives in `~/.agents/skills/`, not in the skills root.
- Repo-local skill - a skill that only makes sense inside one repo and ships with it. Lives in that repo under `.agents/skills/<name>/`, committed, never in a skills root.
- Vault skill - a repo-local skill of the private notes vault. Holds career, people and private-notes material that must not be public. Loads only in sessions run inside the vault; the vault's AGENTS.md names its skills directory.
- References directory - `references/` alongside `SKILL.md`. Holds supporting detail files linked from the skill. Only create if a reference file would be at least 15 lines and is genuinely reusable across workflows.
- Trigger - a phrase or condition that tells the agent to load this skill. Listed in the frontmatter `description` and repeated under each workflow.

## Workflows

### Create a New Skill

Triggers: "add a skill", "create a skill for X".

1. Confirm the skill name (lowercase hyphenated, e.g. `manage-skill`).
2. Decide whether the skill produces a structured artefact. Most do. If yes, draft the output template first (under `references/<artefact>-template.md`) and write the SKILL.md as a thin shell that points at the template. See "Focus on the output, not the how" under Rules below.
3. Pick the home. Does the skill only make sense inside one repo, or hold career, people or private-notes material? Follow "Add or Fix a Repo-Local Skill" instead of the rest of this workflow, in the vault for private material. Otherwise choose a root: does it reference an employer's internal system by name, or only generic tooling? Employer-specific goes to the work root, everything else to the personal root. If the answer is not obvious, ask rather than guess.
4. Resolve that root (see Rules) and create `<skills-root>/<skill-name>/SKILL.md` using the canonical structure below.
5. If the skill needs further supporting reference files (beyond the output template), create them under `<skills-root>/<skill-name>/references/`.
6. If the skill needs a path or config value from the user (work dir, root dir, staging dir, host name), it is a Skill Input. Add the row to the `## Skill Inputs` table in the user-level AGENTS.md and the Preflight block to the skill, per "Portability and single ownership" under Rules. Never write the literal path into the skill. Per-skill triggers belong in the skill's frontmatter `description`, not in AGENTS.md — only cross-skill composite rules go in `## Cross-Skill Composite Rules` there.
7. Publish it — follow "Publish Skills to Harnesses". Until that runs, no harness can load the new skill. Creation is not done without it.

### Publish Skills to Harnesses

Triggers: "sync skills", "relink skills", "publish skills", "run the installer", or immediately after creating or deleting a skill in the skills root.

1. Check whether the installer itself needs a change. It globs every directory in the skills root, so a new skill in the standard layout needs **no edit** — only a re-run. Edit it only when the new skill breaks one of its assumptions:
   - the skill must be installed to a harness dir not in the script's default target list;
   - the skill must be excluded from some harness rather than installed everywhere;
   - the skill's files do not sit in a single self-contained directory under the skills root.
2. Run the installer for the root you changed with `--skills`. Naming no component makes it ask which to install. Use `--dry-run` first when anything in step 1 applied.
3. Read the per-target summary line, one per harness skills dir. Confirm `failed: 0` and that the new skill appears as `link:`. A harness that is not installed on this machine is reported as skipped, which is not a failure. If a real file or foreign symlink occupies that name, the script asks whether to overwrite, skip, or stop — put that choice to the user rather than answering it yourself or reaching for `--force`. Overwriting always keeps a `.pre-install-bak`.
4. If the run fails with `Operation not permitted`, the agent sandbox is blocking writes to the harness dir. Do not retry blind; ask the user to run the script from their own terminal.

### Update an Existing Skill

Triggers: "update a skill", "edit a skill", "tidy up a skill", "improve a skill".

1. Open the existing `SKILL.md`. Read it fresh — the user may have edited it since the last turn.
2. Apply the requested changes, preserving the canonical structure.
3. If reordering, follow the canonical section order strictly.
4. If the change reverses or retires a rule, grep both skills roots for the old wording before finishing. Other skills restate borrowed rules, and a reversal that lands in one file leaves the copies contradicting it. This is mandatory when editing an owner skill (mermaid, text-generation, code-generation).
5. Review the updated skill against "Focus on the output, not the how" and "Portability and single ownership" under Rules. If the skill still explains what the agent already knows, or hardcodes what should be a Skill Input, propose the cuts to the user with a one-line summary of what would be removed and what would stay. Do not cut without their ok.

No re-publish is needed for an edit in place — the harness dirs hold symlinks, so the change is live immediately. Renaming or deleting a skill directory does need a re-publish.

### Install an External Skill

Triggers: "install an external skill", "install a skill from the registry", "add a skill from the registry".

1. Fetch the skill files from the registry or repo the user names.
2. Place all files under `~/.agents/skills/<skill-name>/` — this is the home for third-party and registry skills. Keep them out of the skills root, which is for skills authored or customised here; the installer would otherwise start managing symlinks to code you do not own.
3. The skill directory structure mirrors the source: `SKILL.md` at the root, `references/` and `scripts/` subdirectories as needed.
4. If file creation is blocked on a path (outside whitelisted dirs), note this to the user and ask them to copy the SKILL.md manually.
5. Do not edit the harness `AGENTS.md` for an external skill unless the user asks. External skills must rely on their own frontmatter `description` for trigger routing.

### Add or Fix a Repo-Local Skill

Triggers: "add a repo-specific skill", "this skill is not available in this repo", "the repo's skill is not loading", or a skill that exists under a repo's `.agents/skills/` but no harness offers it.

A skill belongs to a repo when it only makes sense inside that repo and should travel to anyone who clones it. Keep it out of both skills roots: a root skill loads in every workspace.

1. Author or move the skill to `<repo>/.agents/skills/<skill-name>/SKILL.md`, using the canonical structure below. Rovo reads this path directly.
2. Point Claude Code's path at the same files, because it scans `.claude/skills/` and never `.agents/skills/`:

```bash
mkdir -p "$repo/.claude"
ln -sfn ../.agents/skills "$repo/.claude/skills"
```

3. Commit both. The link is what makes the skill work for the next person who clones.
4. Tell the user to restart the session, or `/add-dir` the repo. The skill registry is read at session boot, so a freshly linked skill is not loadable in the current one.

Link the directory, not each skill inside it, so later additions need no further action. The rule against folder-level links applies to `~/.claude/skills`, where a folder link would hide the harness's own skills; a repo-local `../../../../.claude` holds nothing else. Do not run the installer for a repo-local skill: it manages the two skills roots only.

### Add a Workflow to an Existing Skill

Triggers: "add a workflow to X skill", "teach the skill to do Y".

1. Open the existing `SKILL.md`.
2. Add the new `### Workflow Name` section under `## Workflows`, with Triggers and numbered steps.
3. If the workflow needs a reference file, create it under `references/` and link from the workflow section.

### Audit Skills for Drift

Triggers: "audit the skills", "review the skills for drift", "prune the skills", "are any skills stale", "can anything be cut from the skills".

Run the scripted sweeps first. They find the classes of rot that reading alone misses, because each one looks correct in its own file.

1. Hardcoded paths: grep both skills roots for `/Users/`, `~/`, and any vault directory name. Every hit is either a Skill Input the skill failed to declare, or a dead path. Two exemptions: harness-defined locations such as the harness skill dirs, which are fixed rather than user config, and this skill, which names them as its subject matter.
2. Harness-specific tool names: grep for `get_skill`, `open_files`, `create_file`, `find_and_replace_code`, `expand_code_chunks`, `update_todo`, `move_file`, `delete_file`. This skill quotes them deliberately; hits anywhere else are real.
3. Borrowed rules: for each owner skill, grep for its distinctive vocabulary elsewhere in the tree (e.g. `theme`, `rect` for mermaid; sentence-length or heading rules for text-generation). Any hit outside the owner is a restatement to replace with a pointer, and possibly a contradiction.
4. Broken internal links: check every `references/...` link resolves, and every named sibling skill still exists under that name.
5. Then read for the judgement calls: default knowledge the agent no longer needs, snapshot data, notes-to-self, facts stated more than once, and reference files that fell under the 15-line bar.
6. Report findings grouped by severity, contradictions first, line-count savings last. Propose the cuts; do not apply them without the user's ok.

## Rules

Resolving a skills root, in order — stop at the first that works:

1. Read the harness link for a skill known to live in that root (`readlink ~/.claude/skills/manage-skill` for the personal root, or any work skill for the work root); the parent of the target is that root. This survives a repo being moved, so prefer it.
2. Otherwise the personal root is `skills/` in the git repo containing this skill.
3. If neither resolves, ask the user for the path. Do not guess.

Neither root is the answer for a repo-local or vault skill. Those live under their repo, at `.agents/skills/` with `.claude/skills` symlinked to it, or wherever the repo's AGENTS.md says.

Canonical SKILL.md structure (sections in this order, none skipped unless genuinely empty):

```
---
name: <skill-name>
description: >
  One-paragraph description. Include every trigger phrase verbatim, plus any MUST-load
  preconditions. This is the agent's sole routing signal for this skill.
---

# Skill Title

One or two sentences of orienting context. What does this skill operate on?

## Glossary

Key terms the reader needs before reading the workflows. One bullet per term.

## Workflows

### Workflow Name

Triggers: comma-separated trigger phrases or conditions.

Numbered steps.

## Rules

Constraints that apply across all workflows. Use a numbered or bulleted list.

## Allowed Tools (optional)

List only if the skill is restricted to a specific tool subset, and list only
MCP tool names or capability classes. Never harness tool names - see Rules.
```

### Additional rules:
- A skill that exists in the skills root but is not linked into any harness dir is dead weight. Creating or deleting a skill directory is not complete until the installer has run.
- Never skip Glossary if any workflow step uses a term that needs definition.
- Workflows that need only 1-3 steps and no reference files stay inline. Do not create a reference file for them.
- Reference files live under `references/` and must be at least 15 lines to justify extraction.
- Trigger phrases in the frontmatter description must match the triggers listed inside the workflow sections.
- Write trigger phrases specific enough that no two workflows could both match. If two workflows overlap, tighten the triggers rather than adding a routing layer on top.
- After writing or editing any skill, review it against the text-generation skill's Formatting section.

### Portability and single ownership:

Every rule here exists because a skill shipped the opposite and it went unnoticed for months.

- No absolute paths in a skill. Test: would this value differ on another machine, another vault location, or for another user? Then it is a Skill Input, not a literal. Name the variable in the skill (`<work_dir>`), add the row to the `## Skill Inputs` table in the user-level AGENTS.md, and give the skill a `## Preflight: Resolve <var>` block that reads the row and stops with a specific ask if it is missing. Copy the shape from sdd.
- No harness-specific tool names. One copy of each skill is symlinked into Claude Code, Rovo, and Codex, so a tool name that is valid in one is silently wrong in the others. Write the operation, not the tool: "re-read the changed lines", not "call expand_code_chunks". Same for harness APIs - describe loading a skill, do not write `get_skill(...)`. MCP tool names are fine, they are the same wherever the server is connected.
- One owner per rule, everyone else points at it. Restating a borrowed rule guarantees the copies drift apart, and the reader cannot tell which one won. Current owners: mermaid owns all diagram syntax and styling; text-generation owns prose, formatting, and file length; code-generation owns editing discipline; each skill's own template file owns its artefact shape. Name the owner and move on: "the mermaid skill owns every syntax and styling rule; do not restate it here."
- No snapshot data. Import counts, dependency-version tables, "as of" surveys: nobody re-runs them, so they rot into confident wrong answers. Keep the rule the survey produced, drop the numbers.
- No reimplementing a script the skill ships. If the skill carries `scripts/foo.py`, document how to invoke it and which failure modes it exists to prevent. The script is the spec for its own algorithm; a prose copy of it only tells you what the code used to do.
- State each fact once per skill. A step that repeats in every workflow is a Rule, not a step. A reference file that re-opens with the same preamble as its siblings should point at the Rule instead.
- No notes-to-self. A TODO about where a file really belongs, or a line explaining what a past edit changed, is not an instruction to the agent. Take it to a ticket and delete it from the skill.

### Focus on the output, not the how:

- A skill's primary value is the shape of the artefact it produces, not the steps for producing it. The agent already knows how to read files, trace call chains, search the web, run shell commands, and so on.
- For any skill that produces a structured artefact (report, investigation folder, design doc, story draft), put the artefact shape in a template under `references/` and make the SKILL.md a thin shell that points at it.
- The SKILL.md instructs the agent to read the template first and use it as the plan for what evidence to gather. Rule example: "Read the template first. Plan the work around the evidence each section requires."
- Add a rule that the agent must assess whether the template fits the request before gathering evidence, and flag genuine shape misfit to the user with a one-line proposal. Constrain the rule with three guard-rails: when to flag (one decision point, before gathering evidence), what to flag (shape misfit only, not minor awkwardness), how to flag (one-line proposal, await direction).
- The SKILL.md should retain only the non-obvious bits: cross-skill composition (e.g. "load text-generation before writing", "load mermaid before drawing diagrams"), output path discipline, scope constraints (read-only, no comments on tickets, etc.), and the assessment-and-misfit rule. Drop step-by-step instructions for things the agent does naturally.
- A skill whose Workflow section is mostly "open files / search / write report" is a smell. The Workflow should describe novel intent, not default agent behaviour.

### Capture user preferences, not general knowledge:

- For rules-and-principles skills (no artefact, just behaviour), the SKILL.md should contain ONLY content the user would not get from an Opus-class agent's defaults. Anything the agent already does well belongs nowhere in the skill file.
- Before writing or keeping any line in a SKILL.md, ask "would I do this without the line being there?". If yes, cut the line. The skill file earns its existence by changing the agent's behaviour, not by reassuring the reader.
- Test for filler: re-state the title. If a bullet is a paraphrase of the title or skill name, it is filler. Cut it.
- Test for default behaviour: imagine the skill not loaded. If the agent would still do the thing because it is the obvious next step (read files first, separate concerns, prefer Optional over null in Java), the line is restating defaults. Cut it.
- Test for user-specific preference: would the next user on a similar codebase want the same rule? If yes, it is general. If the answer is "this user, because they have been bitten by it", it is a preference. Keep preferences.
- Glossary in a rules skill should define only terms the user has named themselves (e.g. "tidy-up"). Generic concepts ("existing path", "new path") do not need definitions.
- Workflow steps in a rules skill should be deltas the skill adds on top of a composed skill ("X must be byte-for-byte identical"), not the full procedure ("step 1: read code, step 2: extract method"). The procedure belongs to the composed skill or to agent defaults.
- When in doubt during creation or review, propose the slimmer version to the user with a one-line summary of what would survive and what would be cut. Slim is the default; verbose requires justification.

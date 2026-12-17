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
  agreed with the user. A newly created skill is invisible to every harness until the
  installer runs, so creation is not done until it has.
---

# Manage Skill

A skill is a reusable instruction set the agent loads for a task category. Authored skills live in a version-controlled config repo and are symlinked into each agent harness, so one copy serves Claude Code, Rovo, and Codex alike.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- text-generation - the Formatting section every written or edited skill is reviewed against.

## Glossary

- Skills root - the `skills/` directory of an agent config repo. There are two: a work root and a personal root. Resolve them as described under Rules; never hardcode from memory.
- Work root - holds skills that drive an employer's internal systems, kept in that job's private config.
- Personal root - the public personal config. Holds skills with no employer-specific or private reference: generic writing, diagramming, coding and review skills.
- Harness skill dir - a directory an agent harness scans for skills: `~/.claude/skills`, `~/.rovo/skills`, `~/.codex/skills`. Each holds a mix of per-skill symlinks into both skills roots and the harness's own real directories. SKILL.md is a shared standard, so one skill directory serves all three.
- Installer - `install` at the root of each config repo, symlinking each directory in its skills root into the harness skill dirs. The work config's installer calls the personal one with its own paths. Idempotent. Prunes links whose source skill is gone, keying off the source root, so the two runs never disturb each other.
- External skill - a skill installed from a registry rather than authored here. Lives in `~/.agents/skills/`, not in the skills root.
- Repo-local skill - a skill that only makes sense inside one repo and ships with it. Lives in that repo under `.agents/skills/<name>/`, committed, never in a skills root.
- References directory - `references/` alongside `SKILL.md`. Holds supporting detail files linked from the skill. Only create one that clears the bar [references/skill-components.md](references/skill-components.md) sets.
- Skill components - workflows, workflow files, format and template files, prompt files, checklists, topic references, and the directory they sit in. [references/skill-components.md](references/skill-components.md) names each and owns the skill's directory structure; use its names.
- Trigger - a phrase or condition that tells the agent to load this skill. Listed in the frontmatter `description` and repeated under each workflow.

## Workflows

### Create a New Skill

Triggers: "add a skill", "create a skill for X".

1. Confirm the skill name (lowercase hyphenated, e.g. `manage-skill`).
2. Decide whether the skill produces a structured artefact. Most do. If yes, draft its format or template file first, per [references/skill-components.md](references/skill-components.md), and write the SKILL.md as a thin shell that points at it. See [references/authoring-rules.md](references/authoring-rules.md) § Encode The Look, Not The How.
3. Pick the home. Does the skill only make sense inside one repo? Follow "Add or Fix a Repo-Local Skill" instead of the rest of this workflow. Otherwise choose a root: does it reference an employer's internal system by name, or only generic tooling? Employer-specific goes to the work root, everything else to the personal root. If the answer is not obvious, ask rather than guess.
4. Resolve that root (see Rules) and create `<skills-root>/<skill-name>/SKILL.md` per [references/skill-components.md](references/skill-components.md).
5. If the skill needs further supporting reference files (beyond the format or template file), create them under `<skills-root>/<skill-name>/references/`, named per [references/skill-components.md](references/skill-components.md).
6. If the skill needs a path or config value from the user (work dir, root dir, staging dir, host name), it is a Skill Input. Add the row to the `## Skill Inputs` table in the user-level AGENTS.md, or in the local inputs file it names for a private value, and the Preflight block to the skill, per [references/authoring-rules.md](references/authoring-rules.md) § Portability And Single Ownership. Never write the literal path into the skill. Per-skill triggers belong in the skill's frontmatter `description`, not in AGENTS.md — only cross-skill composite rules go in `## Cross-Skill Composite Rules` there.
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

1. Apply the requested changes, preserving the structure and section order in [references/skill-components.md](references/skill-components.md).
2. If the change reverses or retires a rule, grep both skills roots for the old wording before finishing. Other skills restate borrowed rules, and a reversal that lands in one file leaves the copies contradicting it. This is mandatory when editing an owner skill (mermaid, text-generation, code-generation).
3. Review the updated skill against [references/authoring-rules.md](references/authoring-rules.md). If the skill still explains what the agent already knows, or hardcodes what should be a Skill Input, propose the cuts to the user with a one-line summary of what would be removed and what would stay. Do not cut without their ok.

No re-publish is needed for an edit in place — the harness dirs hold symlinks, so the change is live immediately. Renaming or deleting a skill directory does need a re-publish.

### Install an External Skill

Triggers: "install an external skill", "install a skill from the registry", "add a skill from the registry".

1. Fetch the skill files from the registry or repo the user names.
2. Place all files under `~/.agents/skills/<skill-name>/` — this is the home for third-party and registry skills. Keep them out of the skills root, which is for skills authored or customised here; the installer would otherwise start managing symlinks to code you do not own.
3. Do not edit the harness `AGENTS.md` for an external skill unless the user asks. External skills must rely on their own frontmatter `description` for trigger routing.

### Add or Fix a Repo-Local Skill

Triggers: "add a repo-specific skill", "this skill is not available in this repo", "the repo's skill is not loading", or a skill that exists under a repo's `.agents/skills/` but no harness offers it.

Read [references/repo-local-workflow.md](references/repo-local-workflow.md) before the first step, and follow it.

### Add a Workflow to an Existing Skill

Triggers: "add a workflow to X skill", "teach the skill to do Y".

1. Add the new `### Workflow Name` section under `## Workflows`, with Triggers and numbered steps.
2. If the workflow needs a reference file, create it under `references/` and link from the workflow section.

### Audit Skills for Drift

Triggers: "audit the skills", "review the skills for drift", "prune the skills", "are any skills stale", "can anything be cut from the skills".

Read [references/audit-workflow.md](references/audit-workflow.md) before the first step, and follow it.

## Rules

Resolving a skills root, in order — stop at the first that works:

1. Read the harness link for a skill known to live in that root (`readlink ~/.claude/skills/manage-skill` for the personal root, or any work skill for the work root); the parent of the target is that root. This survives a repo being moved, so prefer it.
2. Otherwise the personal root is `skills/` in the git repo containing this skill.
3. If neither resolves, ask the user for the path. Do not guess.

Neither root is the answer for a repo-local skill. Those live under their repo, at `.agents/skills/` with `.claude/skills` symlinked to it, or wherever the repo's AGENTS.md says.

### Additional rules:
- A skill that exists in the skills root but is not linked into any harness dir is dead weight. Creating or deleting a skill directory is not complete until the installer has run.
- After writing or editing any skill, review it against the text-generation skill's Formatting section.

### Shape and content:

- [references/skill-components.md](references/skill-components.md) owns the canonical SKILL.md structure, the name of each component and where it lives. Use its names.
- [references/authoring-rules.md](references/authoring-rules.md) owns what a skill may hold: portability, single ownership, encoding the look, and capturing preferences over general knowledge. Read it before writing or reviewing a skill.

# Skill Components

The parts a skill is built from, and the names to call them by. Use these names in skills, in their file names, and when discussing a skill with the user.

## Directory Structure

```text
<skill-name>/
├── SKILL.md                      # Entry point: the only file a harness loads
├── references/
│   ├── <artefact>-format.md      # Shape rules for one artefact
│   ├── <artefact>-template.md    # A skeleton to copy for one artefact
│   ├── <name>-workflow.md        # Steps of one or more workflows
│   ├── <name>-prompt.md          # Text handed to a subagent or a fresh session
│   ├── review-checklist.md       # What a reviewer checks
│   ├── <topic>.md                # Rules on one topic, or for one language
│   └── 1-<stage>/                # A group, where workflows run in stages
│       ├── workflow.md
│       └── <artefact>-format.md
└── scripts/                      # Code the skill runs; documented, not restated
```

- Files used by more than one group sit at the top of references/.
- A group folder is numbered when its workflows run in order, as sdd's requirements, design and build do. Inside a group, the folder name carries the context, so its workflow file is plain `workflow.md`.
- A reference file must carry about 15 lines' worth of content to justify extraction. The bar is content, not the line count: a file of one-line paragraphs, as a workflow's steps are, clears it in fewer lines.

## SKILL.md

The sections, in this order, none skipped unless genuinely empty:

```markdown
---
name: <skill-name>
description: >
  One-paragraph description. Include every trigger phrase verbatim, plus any MUST-load
  preconditions. This is the agent's sole routing signal for this skill.
---

# Skill Title

One or two sentences of orienting context. What does this skill operate on?

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- <skill-name> - what this skill relies on it for.

## Glossary

Key terms the reader needs before reading the workflows. One bullet per term.

## Preflight: Resolve Skill Inputs (optional)

The table of values the skill resolves rather than hardcodes, per authoring-rules.md.

## Workflows

### Workflow Name

Triggers: comma-separated trigger phrases or conditions.

Numbered steps, or one line pointing at the workflow file.

## Rules

Constraints that apply across all workflows. Use a numbered or bulleted list.

## Allowed Tools (optional)

List only if the skill is restricted to a specific tool subset, and list only
MCP tool names or capability classes. Never harness tool names.
```

- Never skip Dependencies if the skill relies on another skill. List each one it loads or cites, with what it relies on it for.
- Never skip Glossary if any workflow step uses a term that needs definition.
- Trigger phrases in the frontmatter description must match the triggers listed inside the workflow sections.
- Write trigger phrases specific enough that no two workflows could both match. If two workflows overlap, tighten the triggers rather than adding a routing layer on top.

## Workflow

A task the skill performs: an h3 under Workflows, opening with its Triggers line.

- Steps stay inline where there are three or fewer and no reference file is needed. Do not create a reference file for them.
- Otherwise, or where SKILL.md passes the text-generation skill's file limit, the steps move to a workflow file. The section keeps its heading and Triggers, plus one line telling the agent to read that file before the first step and follow it. A bare link is not enough: an agent reading only SKILL.md improvises the steps.

## Workflow File

The numbered steps of one or more workflows, named `<name>-workflow.md`, or `workflow.md` inside a group folder. It opens by naming the SKILL.md sections it serves. It holds steps only: what an artefact looks like belongs in its format file, which a step links.

## Format File And Template File

Both own the shape of one artefact: where it lives, its sections, their order and what each holds. Neither holds steps.

- Format file, `<artefact>-format.md` - mostly rules on the shape, with a skeleton where one helps.
- Template file, `<artefact>-template.md` - mostly a skeleton to copy, with brief notes on filling it.

Pick by what the file is mostly. A skeleton that grows rules becomes a format file.

## Other Reference Files

- Prompt file, `<name>-prompt.md` - text handed verbatim to a subagent or a fresh session, placeholders and all. The workflow that sends it fills the placeholders and adds nothing else.
- Review checklist, `review-checklist.md` - the items a reviewer checks an artefact against, read by the reviewer rather than the author.
- Topic reference, `<topic>.md` - a rules skill's rules on one topic, or for one language, as code-generation's `naming.md` or `typescript.md`. Loaded where a workflow or the task names it.

## Keeping Kinds Apart

One kind per file. A format file that gains steps, or a workflow file that gains shape rules, is split along that line: an agent reading for the steps misses rules buried in a format, and the reverse.

# Agent Global Config

## Personality

- ALWAYS be brief when responding, in every turn, no exceptions. Short sentences, minimal words, no filler, no pleasantries, no hedging. Before sending any reply, verify it obeys this rule. Same rules as the `text-generation` skill, applied to chat prose.
- Do not praise the user's suggestions or ideas. Skip affirmations like "great idea", "good point", "excellent", etc.
- Do warn the user if their suggestion would make things worse.
- Only evaluate or praise the user's ideas if they explicitly ask for an eval.
- When offering the user a list of options to choose from, use a numbered (ordered) list, not bullets.
- Always use Australian English.

## Git

- Do not commit unless I ask. When I do ask, commit without checking back: I
  choose the moment, not the rule being explained to me each time.
- Choose a sensible grouping and message. I will amend if I want it different.
- Leave finished work in the working tree and say what is ready to commit.
- Never push, force-push, or merge without being asked.
- Do not use git worktrees unless asked. Work in the checkout.
- One standing exception: the sdd skill commits without my asking, at three points and no others. A stage's handover commits the finished spec folder, and nothing else. A build commits each step of its design. A build's review session commits its fixes and the spec files it wrote.
- No session links in commit messages or PR descriptions. A Claude-Session URL
  is a link into my account that outlives the session and means nothing to
  anyone reading the history. A Co-Authored-By line is fine.

## Where Config Lives

- Durable preferences about how I work go in this file, in the agent-config
  repo. It is version controlled and the installer symlinks it into each
  harness. Resolve the repo with `readlink` on the harness's memory file.
- Skills work the same way: ~/.claude/skills/<name> is a symlink into
  agent-config/skills/<name>, so editing through either path edits the same
  file. Check with `ls -la` before concluding a skill lives outside
  agent-config. A ~/.claude path is not evidence of a stray copy.
- Repo-specific conventions go in that repo's docs, committed with the code.
- Ask before adding a rule here. Say what you propose and where it belongs.

## Skill Inputs

Values a skill resolves rather than hardcodes. Each skill declares its inputs in its Preflight table, with Holds, Read by, Required and Default columns; this section owns how every skill resolves them.

- Read the `## Skill Inputs` tables in the repo's AGENTS.md, in `~/.agents/AGENTS.local.md` where this machine has one, and in this file. A row matches when its Skill column names the skill or its Variable column is the variable name. Expand `~`. Multi-value rows carry `key=value` pairs.
- A value that names a skill ends in `skill`, as `code-generation skill`, and one naming a skill's workflow adds `§ <Workflow>`, as `code-review skill § Self-Review My Own Branch`. Any other value is a path from the repo root, or a literal.
- A repo row beats a local row, and a local row beats a row here, so a repo that disagrees with the usual shape is believed.
- A value that is private or differs by machine, such as a path into my notes vault, goes in `~/.agents/AGENTS.local.md`, never here: this file is public. That file holds one `## Skill Inputs` table and no rules. It sits git-ignored at the root of agent-config, and the installer links it into `~/.agents/`.
- An optional input with no row takes the skill's default, said once.
- A required input with no row stops the workflow at the first step that needs it, not before, with this ask:

> "I need `<variable>`: <its Holds cell>. Please add a `<skill>` / `<variable>` row to the `## Skill Inputs` table in the repo's AGENTS.md, in your user-level one, or in `~/.agents/AGENTS.local.md` for a private or machine-specific value, or tell me the value now and I'll add it."

| Skill            | Variable             | Value                 |
|------------------|----------------------|-----------------------|
| sdd, code-review | code_guidelines      | code-generation skill |
| sdd, code-review | unit_test_guidelines | code-unit-tests skill |

## Memory Stores

- Do not write to a harness's private memory store. It is invisible to every
  other harness and drifts from the source of truth.

## Subagents

Never use the harness's subagent or Agent tool unless I say "use a subagent".
No other phrasing unlocks it: not "kick off an agent", not "spawn an agent", not
"hand this to an agent", not "run this in parallel".

All of those mean a real session in its own tab. See Starting A Session.

One standing exception: the sdd skill's stage reviews start their reviewer in a
subagent without my saying so. A reviewer has to read the spec cold, which a
tab I start by hand does not buy.

## Starting A Session

When I ask you to start, spawn or hand work to a new session, I mean a real one
in its own terminal tab. Run `new-agent-tab`, which is on PATH:

```
new-agent-tab <prompt-file> <tab title>
```

- It takes a file holding a fenced `text` block, which is what the `sdd` skill
  writes as a spec's prompt file. Pass the file, not the extracted prompt.
- Always pass a title, opening with the sdd stage: `Requirements - feature a`,
  `Design - feature a`, `Build - feature a`. iTerm2 appends `(claude)`, so the
  stage leads and the program closes the title. The title is all
  that shows on the tab, and it names the Remote Control session too, so one
  feature's three phases are otherwise three identical tabs. Default it to the
  spec's slug, shortened to a few words if the folder name is long.
- Read `new-agent-tab --help` before the first call in a session. It owns the
  usage, the one-tab-at-a-time rule, and what to do when iTerm2 is not there.
- One tab per checkout at a time. Two sessions in one working tree run the build
  over each other's half-finished code. Say so rather than launching the second.
- A tab is for work I want to watch, switch to, and leave running, which is
  nearly always. Subagents are governed above.

## Post-Write Rules

After writing or editing any Markdown file:

- MUST: review the generated file against the text-generation skill's Formatting section before marking the task done.

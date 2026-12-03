# Where Owl-Specific Rules Live

The code-generation skill is language-independent and repo-neutral. The six
repo-specific rules in [3-derived-rules.md](3-derived-rules.md) need a home in
this repo, and two existing docs already contradict them.

## Recommendation

Put the rules in docs/AGENTS.md, which every agent session already loads, and
keep architecture/7-package-design.md as the per-package detail it links to.
No new file: AGENTS.md is 100 lines and the additions replace text that is
now wrong, so the length barely moves.

| Rule                                          | Lands in                                   | Replaces                                          |
| --------------------------------------------- | ------------------------------------------ | ------------------------------------------------- |
| 1. Six engine folders, five root files        | AGENTS.md Package Layout                   | The models/ and views/ paragraph                  |
| 2. Repository scope stated by the package     | AGENTS.md Services And Value Objects       | Nothing; one added bullet                         |
| 3. Tagged union as a kind field over an enum  | Skill references/typescript.md             | Already there, so no repo copy                    |
| 4. Hooks with a ports interface               | Skill references/typescript.md, React      | Already there; AGENTS.md names useEngineEvents    |
| 5. Obsidian prefix, descriptionForModel/User  | AGENTS.md Services And Value Objects       | Nothing; one added bullet                         |
| 6. Append before the first defaulted param    | Skill references/typescript.md             | Already there, so no repo copy                    |

## Edits to docs/AGENTS.md

Package Layout, rewritten

- Engine splits into six concept folders: turn, tools, waiting, note-editing, note-binding, prompting. A value object sits beside the service that reads it, not in a models folder.
- The root holds only what spans the folders: EditEngine, ToolDispatcher, EngineFactory, TurnProgressPublisher and TurnStep.
- The placement test for tools/: it takes a ToolCall and returns a result. NoteEditor takes an EditOperation, so it is not a tool.
- Session keeps views/ for React components and Obsidian view classes. A component holds what it decides; subscriptions that only dispatch go in a hook, as useEngineEvents does.
- Link to architecture/7-package-design.md for the dependency direction, after that file is corrected.

Services And Value Objects, two bullets added

- A repository is any holder of state across calls, and the package states its scope. Everything under engine/turn dies with the turn; a session-scoped set lives in TurnRunnerFactory.
- Anything about commands carries the Obsidian prefix once it leaves commands/. A value read by both the model and the panel has descriptionForModel and descriptionForUser.

Code Conventions, done

The size limits now match the skill: 120 lines per file, 20 per function, 10
files per package.

## Edits to architecture/7-package-design.md

It still counts engine as seven root files in a flat layout. Redraw the table
with the six folders and the five root files, and keep the dependency
direction diagram, which is still right.

## Why not a repo-local skill

A repo-local skill under .agents/skills would need a symlink from .claude/skills
and a session restart to load, and it would duplicate what AGENTS.md already
says. AGENTS.md loads on every session with no setup, which is what a
convention needs.

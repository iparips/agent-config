# Add Or Fix A Repo-Local Skill

The steps of ../SKILL.md § Add or Fix a Repo-Local Skill.

A skill belongs to a repo when it only makes sense inside that repo and should travel to anyone who clones it. Keep it out of both skills roots: a root skill loads in every workspace.

1. Author or move the skill to `<repo>/.agents/skills/<skill-name>/SKILL.md`, per [skill-components.md](skill-components.md). Rovo reads this path directly.
2. Point Claude Code's path at the same files, because it scans `.claude/skills/` and never `.agents/skills/`:

```bash
mkdir -p "$repo/.claude"
ln -sfn ../.agents/skills "$repo/.claude/skills"
```

3. Commit both. The link is what makes the skill work for the next person who clones.
4. Tell the user to restart the session, or `/add-dir` the repo. The skill registry is read at session boot, so a freshly linked skill is not loadable in the current one.

Link the directory, not each skill inside it, so later additions need no further action. The rule against folder-level links applies to `~/.claude/skills`, where a folder link would hide the harness's own skills; a repo-local `../../../../.claude` holds nothing else. Do not run the installer for a repo-local skill: it manages the two skills roots only.

# Audit Skills For Drift

The steps of ../SKILL.md § Audit Skills for Drift.

Run the scripted sweeps first. They find the classes of rot that reading alone misses, because each one looks correct in its own file.

1. Hardcoded paths: grep both skills roots for `/Users/` and `~/`. Every hit is either a Skill Input the skill failed to declare, or a dead path. Two exemptions: harness-defined locations such as the harness skill dirs, which are fixed rather than user config, and this skill, which names them as its subject matter.
2. Harness-specific tool names: grep for `get_skill`, `open_files`, `create_file`, `find_and_replace_code`, `expand_code_chunks`, `update_todo`, `move_file`, `delete_file`. This skill quotes them deliberately; hits anywhere else are real.
3. Borrowed rules: for each owner skill, grep for its distinctive vocabulary elsewhere in the tree (e.g. `theme`, `rect` for mermaid; sentence-length or heading rules for text-generation). Any hit outside the owner is a restatement to replace with a pointer, and possibly a contradiction.
4. Broken internal links: check every `references/...` link resolves, and every named sibling skill still exists under that name.
5. Then read for the judgement calls: default knowledge the agent no longer needs, snapshot data, notes-to-self, facts stated more than once, and reference files that fell under the bar [skill-components.md](skill-components.md) sets for one.
6. Report findings grouped by severity, contradictions first, line-count savings last. Propose the cuts; do not apply them without the user's ok.

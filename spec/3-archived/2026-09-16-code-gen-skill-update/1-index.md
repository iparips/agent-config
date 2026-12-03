# Code Generation Skill Update

Specs 15 to 18 refactored code an agent wrote. This folder derives the rules
that would have produced the refactored shape from the start, and compares
them with the code-generation skill.

- [2-findings.md](2-findings.md) - eleven kinds of change, each with before, after and the reason given
- [3-derived-rules.md](3-derived-rules.md) - 22 generalisable rules and six repo-specific ones, with a why and an example each
- [4-skill-comparison.md](4-skill-comparison.md) - rule-by-rule status against the skill, then the edits to make
- [5-skill-layout.md](5-skill-layout.md) - the split into a Core part and language references, laid out to the text-generation rules
- [6-owl-specific-home.md](6-owl-specific-home.md) - where the six repo-specific rules go in this repo, and which docs they correct

## The two commits

| Point    | Hash    | Subject                                                |
| -------- | ------- | ------------------------------------------------------ |
| Baseline | 7d881d7 | Move docs for future features into a separate folder   |
| Current  | ce12a69 | Split the turn services along what each one does       |

Thirty-nine commits lie between them. The first, f7a9ae8, is the sub-package
split; its parent is 7d881d7.

One caveat on the baseline. The tree at 7d881d7 already holds the engine files
in their six folders: the docs commit carried the moves, and f7a9ae8 rewrote
the imports. The flat layout, with 24 files in engine/ and 13 in engine/models,
is at 6f50f9f, the parent of 7d881d7. Layout evidence in the findings comes
from there; every other diff is against 7d881d7.

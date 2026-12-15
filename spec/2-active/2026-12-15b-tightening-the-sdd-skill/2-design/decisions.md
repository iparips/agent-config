---
created: 2026-12-15
updated: 2026-12-15
---

# Decisions

## Decisions

### D7: The main skill file is still too long after the layout move: move the review steps out too, or leave it over? [resolved 2026-12-15]

Move the review steps out. Taken by default, during the build.

skills/sdd/SKILL.md has a limit of 120 lines. The requirements say moving the layout rules to artifacts-directory.md brings it "within the file limit". With that move made, the long bullets split and the frontmatter unwrapped, it was 134 lines.

Scenario: an agent loads the sdd skill to review a stage.

- Move the review steps out: under Review A Stage it finds the triggers and one line sending it to references/review-workflow.md, as the three stage workflows already do. SKILL.md is 120 lines.
- Leave it over: the eight steps sit in SKILL.md, which stays 14 lines past the limit.

| Option                    | Cost                                                     |
|---------------------------|----------------------------------------------------------|
| Move the review steps out | One more file to open before a review                    |
| Leave it over             | The spec ends with the file it set out to fix still long |

Recommend moving them: the manage-skill skill already allows it for a SKILL.md past the limit.

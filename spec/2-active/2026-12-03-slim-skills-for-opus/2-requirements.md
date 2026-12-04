---
created: 2026-12-03
updated: 2026-12-03
---

# Slim Skills for Opus-Class Models

## Motivation

The skills total about 3,400 lines across 34 files. Much of that teaches an Opus-class model what it already does, or explains the reasoning behind a rule more than once. Every surplus line costs context in every session that loads the skill, and buries the rules that change behaviour. The repo is also now public, and some skills still carry habits from an employer's codebase.

## Principles

1. Keep what sets the look of an artefact. Layout, numbering, headings, diagram style, table shape, naming and the folder a file lands in are preferences no model infers. They are the main thing these skills exist to encode.
2. Keep rules that override a default the model would otherwise apply: size limits, byte-for-byte extraction, one test per branch, no theme in mermaid.
3. Cut anything a capable model does without being told: read before editing, trace from source, avoid guessing, ask when inputs are missing.
4. State each rule once, in its owning skill. Keep the reasoning for a rule only where the rule looks arbitrary without it, in one sentence.
5. Keep examples where the shape is easier to see than to describe, and drop ones that restate the rule beside them.
6. Remove anything tied to one employer's systems or codebase, or move it to the work config.

## In Scope

Findings per skill, largest first. Line counts include references.

### sdd (869 lines)

- Done: Cut the two-prompt rationale. It's stated in the Glossary, Rules, design-prompt-format.md and implementation-prompt-format.md. Keep it once.
- Done: the work-shaped parts are removed (D1). That covers the feature-flag, gating and rollout sections in design-conventions.md, Rollout Stories and the vault link form in requirements-file-format.md, and the gate line in pr-description-format.md.
- Done: the "performance note" suggestion is removed from pr-description-format.md.
- Done: Replace the categorised `Changes/Investigations/Reviews/Discovery` example in artifacts-directory.md with the plain stage layout this repo uses.
- Done: Change "Ilya" to "the user" in SKILL.md and decisions-file-format.md.
- Keep: the spec-folder layout and numbering, the frontmatter, the decisions states, the acceptance-criteria shape, the design section order, and the unit-test outline.

### code-generation (559 lines)

- Done: The references restate the SKILL.md rules before their examples. blocks.md repeats "What a call returns", and naming.md repeats the method-naming bullets. Keep the rules in SKILL.md, and keep only the tables and worked examples in the references.
- Done: Cut Completing a Rename down to its one non-default rule: grep for the old name, including docs and comments, and expect zero hits.
- Done: the Java example in existing-files.md is neutral, and gating.md is deleted (D1).
- Keep: the size limits, the package stages, the building blocks and their parts of speech, the naming tables, the Outcome shape and the comment rules.

### code-review (529 lines)

- The call-graph contradiction is fixed: new on top and expanded, old collapsed below, in both templates (D4).
- Done: `issues.site_host`, the two-logger split, the gate check and the pointer to a repo's rule files are removed (D1).
- Done: The folder-numbering rules appear three times in report-template.md, and the 3-tests.md spec twice. Keep one of each.
- Keep: the folder shape, the coverage markers, the self-review findings shape and the checks table.

### code-unit-tests (257 lines)

- Done: java.md restates the SKILL.md builder and mocking rules at length. Keep only the JUnit, Mockito and AssertJ mechanics and the code examples.
- Done: the examples drawn from employer code use neutral names.
- Keep SKILL.md almost as it is. It's already close to pure preference.

### mermaid (215 lines)

- Done: "No theme, no background rect" is stated four times. Keep the intro line and the Background rects section.
- Done: the sequence example uses neutral participants.
- Keep: the safe defaults, the bracketed system suffix, the arrow legend, the modelling rules and the capitalisation rule.

### text-generation (215 lines)

- Done: Caveman lite, Chat Replies and Be Succinct overlap. Merge them into one section.
- Done: Compress the Splitting Convention to its rules. Keep the example index.
- Done: Drop "Diagrams Beat Prose", which a capable model already applies.
- Keep: the comprehension limits, the formatting rules, the backticks and system-suffix rules, the table padding and the ToC rule.

### manage-skill (207 lines)

- Done: Compress "Focus on the output" and "Capture user preferences" from essays into rules.
- Done: Add principle 1 above: a skill's main job is to encode how the artefact looks.

### investigate-code (149 lines)

- Done: Rules 1 and 7 repeat the opening lines. Cut them.
- Done: Make the Ownership section generic. Drop the chat channel and service catalogue.

### context-audit (136 lines plus script)

- Done: the vault paths are gone, and the audit runs only when asked (D2).

## Out of Scope

- Changing what any skill produces. The output should look the same before and after; only the instructions get shorter.

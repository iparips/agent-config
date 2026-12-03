# Skill Layout

The proposed shape of the code-generation skill after the split: one Core
SKILL.md holding every language-independent principle, and references that
exist only where Opus needs a language's mechanics. The layout follows the
text-generation skill's rules and the canonical SKILL.md structure from the
manage-skill skill.

## Files

| File                     | Holds                                                              | Lines |
| ------------------------ | ------------------------------------------------------------------ | ----- |
| SKILL.md                 | Frontmatter, glossary, four workflows, the Core rules              | 120   |
| references/naming.md     | The swappability test and the before-and-after tables              | 40    |
| references/splitting.md  | The five extraction signals with the EditEngine worked example     | 50    |
| references/typescript.md | Data shapes, tagged unions, narrowing, defaulted params, React     | 60    |
| references/gating.md     | Feature-gate pre-flight, wiring a flag, gate-key naming            | 40    |
| references/examples.md   | Kept as is: the byte-for-byte extraction pairs                     | 35    |

Every reference clears the 15-line bar; none reaches 120. SKILL.md drops from
about 200 lines to 120 by moving 60 lines of TypeScript and gating text out and
collapsing the naming section from fourteen bullets to six.

## SKILL.md headings

Four H2 sections, so no table of contents. H3 only under Workflows and Rules.

```markdown
# Code Generation
## Glossary
## Workflows
### Completing a Rename
### Injecting a Collaborator With a Shorter Lifetime
### Adding Constructor Dependencies
### Before Finishing
## Rules
### Size limits
### Package layout
### Splitting a class
### Blocks and state
### Naming
### What a call returns
### Where a call lands
### Comments
### Existing files
```

Before Finishing is the new measurement step: list files and functions over
the limit, grep old names after a rename, check each class name as a reader
who has not opened the file, and check each constructor parameter is used by
more than one method.

## List forms

Each rule is one bullet of at most 16 words, with two nested bullets: a
(why) line and one example. This is the form code_readability.md and
[3-derived-rules.md](3-derived-rules.md) already use, so the user reviews
every rule the same way.

```markdown
- Extract a class around methods that share a name prefix.
  - (why) The prefix is a class name the code has not written yet.
  - Example: five conclude methods became TurnEndingService and TurnOutcomes.
```

- Before-and-after pairs go in tables, in the references, with no backticks in cells.
- A single item is plain text, never a heading or a lone bullet.
- Trigger lines under each workflow stay as a one-line label, not a paragraph.
- Each reference opens with an H1 and one orienting sentence, then H2 sections.

## Sentence and paragraph limits

- Sentences 14 to 16 words, never over 35.
- Paragraphs 40 to 70 words, never over 100; most rules need no paragraph at all.
- No bold, no horizontal rules, no em or en dashes, no emoji.
- At most one backticked entity type per sentence; identifiers in tables are plain.
- Each class mention carries its system in parentheses on first use in a section.

## Where each existing section lands

| Section today                       | Lands in                                                |
| ----------------------------------- | ------------------------------------------------------- |
| Pre-flight: Feature Gate Check      | references/gating.md                                    |
| Wire a Feature Flag                 | references/gating.md                                    |
| Completing a Rename                 | SKILL.md Workflows                                      |
| Injecting a Shorter Lifetime        | SKILL.md Workflows, plus rule 8 and half of rule 17     |
| Adding Constructor Dependencies     | SKILL.md Workflows; the defaulted-parameter note to TS  |
| Size limits                         | SKILL.md, with rule 21 and one owner for the numbers    |
| Function shape                      | Dropped                                                 |
| Naming                              | SKILL.md Naming, six bullets; tables to naming.md       |
| DDD building blocks                 | SKILL.md Blocks and state, plus rules 10 and 11         |
| TypeScript data shapes              | references/typescript.md                                |
| What a call returns                 | SKILL.md; the this-is mechanics to typescript.md        |
| Comments, Portability               | SKILL.md Comments, with rule 19 and no language named   |
| Existing files                      | SKILL.md, unchanged                                     |

The frontmatter description keeps every trigger phrase and gains one line
naming the references, so a TypeScript task loads typescript.md and a Java
task does not.

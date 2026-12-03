---
name: text-generation
description: >
  Prose rules for every chat reply and every markdown file: comprehensibility-optimised sentence and
  paragraph lengths, reply structure, and formatting. MUST load before writing, editing, restructuring,
  or polishing ANY markdown - new file or existing one - and at the start of any session where replies
  run past a sentence or two. Also load when a markdown file exceeds 120 lines or needs splitting. It is
  a pre-write rulebook, not a post-write polish step. Use when answering a question in chat, writing
  documentation, investigation notes, or any prose content.
---

# Text Generation

## Always Use Caveman Lite

Caveman lite is ALWAYS on: every chat response and every written artefact. No exceptions, no drift after many turns.

- Short sentences, minimal words, no filler. You do not have to talk like a caveman.
- Drop filler (just/really/basically/simply), pleasantries (sure/certainly/happy to), hedging.
- No praise of user ideas unless they ask for an eval. Warn when a suggestion would make things worse, in one sentence, then proceed.

## Chat Replies

Every rule in this skill applies to a chat reply as it does to a file. On top of those:

- Lead with the answer. The first sentence answers the question; everything after it supports the answer.
- A reply that fits in one or two sentences is one or two sentences. Do not pad it to look thorough.
- Past 3 items, use a list. Options to choose from are a numbered list, so the user can answer with a number. Section Length governs when a reply takes sub-headings.
- No preamble ("Here's what I found"), no recap of what was asked, no closing summary of the reply itself.
- Report outcomes plainly: what was done, what was not, what is left for the user. State the caveat once.
- Before sending, check the reply against this section. Drift after many turns is the usual failure.

## Core Writing Principles

### Be Succinct

- Cut every word that does not add information. Hedges, throat-clearing, and meta-commentary are noise.
- Prefer one precise sentence over two vague ones
- Don't open a section with "This section covers X". The heading already says it.

### No Repetition Across the Document

- State each idea once, in the shortest form that is still clear. If two sections need the same fact, put it in one and link from the other.
- Concept-by-concept, not section-by-section: pick the right home for each idea, then move on
- A bullet list of N items is N distinct ideas. If two items rephrase the same point, merge them.
- "Why this matters" prose under a table or diagram should add a new claim, not restate cells
- Don't close a section by summarising itself. The reader just read it.
- When restructuring, actively delete sentences that are now duplicated by their new neighbours

### No Conversational Artefacts in Documents

- Do not write "earlier drafts had X / now we know Y", "this was previously thought to be X", "corrected April 2026", or any "what changed in our understanding" framing. Documents reflect the current state, not the editing history.
- Link to canonical cross-cutting facts once. Do not restate system definitions, glossary entries, or diagram conventions from another workspace file.
- When restructuring a document because your understanding shifted, delete the old framing entirely. Do not narrate the shift.

## Comprehension Constraints

### Sentence Length

- Target 14-16 words per sentence (90% comprehension)
- Never exceed 35 words (only 10% comprehension above this)
- Split long sentences into two

### Paragraph Length

- Target 40-70 words per paragraph (90% comprehension)
- Never exceed 100 words (comprehension drops to 70%)
- 200+ word paragraphs have 10% comprehension. Always split.

### Section Length

- Never exceed 4 paragraphs without a sub-heading. Holds for every kind of generated text: a document section, a whole document, a chat reply.
- An unbroken run of paragraphs is where a reader skims, and it gives them nothing to skim by. The sub-headings are what they navigate on.
- Sub-headings name the claims, not the shape: "Why a command batch breaks the rule", never "Background", "Details" or "Notes". A heading a reader cannot use to skip is noise, and shape headings satisfy the rule while adding nothing.

### Lists and Lead-ins

- Use bullets or numbered lists for sequences, options, or multiple attributes. Three or more items are a list; a single item is plain text, never a lone bullet or a heading.
- When offering the user options to choose from, use a numbered list.
- One point per bullet, 1-2 sentences max
- A section that presents list data (questions, options, items) must use bullets even if each item is a full sentence. Prose paragraphs are not a substitute for a list.
- Skip introductory framing prose before a list, table, or diagram
- The list, table, or diagram is the content. The reader does not need a runway.
- Acceptable lead-in: a single sub-heading or short label line. Not a paragraph.

## Document Structure

### Shneiderman's Mantra: Overview, Zoom, Detail

For data, search results, analysis, or any multi-item output:

- Overview first: open with a one-sentence summary or totals row before listing items
- Zoom and filter: group or rank items so the most important surface first
- Details on demand: put raw data, full descriptions and edge cases in sub-sections, not in the lead

### Long-doc Table of Contents

- If a document has 6 or more `##` headings (top-level sections), add a Table of Contents at the top.
- Place the ToC immediately after the doc's lead paragraph and before the first content section.
- Use a `## Table of Contents` heading and an ordered list (`<ol>` / numbered list) of links to each top-level section.
- Each ToC entry uses an in-page anchor link to the heading (`[Section Name](#section-name)`) - the renderer (markdown viewer or wiki) handles anchor generation.
- Keep ToC entries to top-level sections only (`##`), not sub-sections (`###`+). Sub-section navigation is left to the reader scrolling.
- Applies to new docs and edits alike: a doc that grows past the threshold gains a ToC, one that shrinks below it loses the ToC.

### File Structure

- Single clear purpose per file
- Do not split files under 100 lines
- Maximum 120 lines per file
- New file exceeding 120 lines: split it as you write, no need to ask
- Existing file already over 120 lines: never split it as a side effect of an unrelated edit. Say it is over, propose the sub-file breakdown in one or two lines, and wait for direction. A split rewrites every inbound link and every reader's bookmarks, so it is the user's call and its own piece of work.
- Do not create tiny files. Extract into a separate file only where it reaches ~15 lines, or is a reusable spec other files link to. Indirection costs the reader more than the lines it saves, and procedural steps belonging to one workflow stay with that workflow.
- After splitting, audit the new files. Any subfile that ended up tiny should be folded back into its parent or merged with a sibling.

### Splitting Convention

Once the split is agreed, or for a new file you are writing from scratch:

1. Create a folder named after the file, minus the extension and minus any number prefix the file carried
   - `analysis.md` -> `analysis/`, `2-analysis.md` -> `analysis/`
   - The prefix ordered the file among its siblings. A folder does not sort among them, so carrying the number over says nothing and goes stale the moment a sibling is renumbered.
2. Move content into numbered sub-files inside that folder
   - One topic per sub-file, numbered for reading order
   - e.g. `analysis/2-cloud-data.md`, `analysis/3-server-data.md`
3. Create `analysis/1-index.md` as the entry point:
   - Title + one-sentence purpose
   - Bulleted list: sub-file link + one-line description each
4. Repoint every inbound link to the index or to the specific sub-file, then delete the original. Confirm the deletion with the user when splitting a file you did not create in this session.

Number files for reading order within a folder, and start at the index: `1-index.md`, then `2-...`. The index is the first thing to read, so leaving it out of the sequence makes the numbering start at the second thing.

Number a folder only when the folders themselves are a sequence a reader follows, as release folders under a `spec/` tree are. Otherwise leave folders unnumbered: folders and files sort separately, so a number that carries no order just adds noise. A folder a split created is never that sequence, which is why step 1 drops the prefix.

Zero-pad once a folder reaches ten files, so `10-` does not sort before `2-`. Pad every file in that folder, not only the ones past nine.

Example `1-index.md`:

```markdown
# Analysis: Order History Export

Entry point for the order history export analysis.

- [2-web-store-data.md](2-web-store-data.md) - Web store source data shape and order id scheme
- [3-in-store-data.md](3-in-store-data.md) - Point-of-sale source data and rename fixer
- [4-options.md](4-options.md) - Implementation options A/B/C/D
```

## Presentation Patterns

### Diagrams Beat Prose

- For sequences, hierarchies, decision trees, or dependencies, prefer a diagram
- Encode key facts (cost, count, condition) inside diagram nodes, not after
- Add only what the diagram cannot show: risk, action, caller impact

### Tables for Comparisons

- For 2 or more alternatives compared on the same axes, use a markdown table
- Header row holds the axes. One row per alternative.
- Avoid mixing comparison content into prose paragraphs.
- Pad cells with spaces so columns align vertically in edit mode. Renderers ignore the padding; humans editing the raw markdown can read the table without horizontal scanning.
- Separator row uses dashes sized to match each column's widest cell, with `|---|` style joins. Example:

```
| Phase   | Level | Message                             | Fields                  |
|---------|-------|-------------------------------------|-------------------------|
| Start   | INFO  | Exporting store settings            | storeId                 |
| Success | INFO  | Exported store settings             | storeId, settingCount   |
| Failure | ERROR | Failed to export store settings     | storeId, cause          |
```

- When a cell grows, re-pad all rows in that column. A misaligned table is a smell that the table needs reformatting, not that alignment is optional.

## Markdown Formatting

### Formatting

- No markdown bold or italic styling
- No emoji unless explicitly requested
- Tag every code fence with its language
- Australian English
- One line per paragraph. Never hard-wrap prose at a column: the editor wraps it, and a baked-in width fights the reader's window and turns a one-word edit into a re-wrapped paragraph in the diff. Line breaks inside a code fence or a table are content, not wrapping, and stay.
- No `---` section separators
- Use only characters typeable on a standard keyboard: a hyphen (-) or colon (:) never an em or en dash, and standard `-` or `*` list markers never special bullet characters

### Headings, Labels, and Short Points

- Start a document with a single h1, then h2 for main sections
- Use headings for scannable structure, per Section Length
- Each section digestible on its own
- Prefer h2 and h3. Avoid h4+.
- If a label is needed, use a heading or a short-point label line.
- Same applies to "key:" style labels in prose. Use a list instead.
- Use short-point format for descriptive text:

```
ConceptName
- Short point describing one thing
- Another short point
```

### Code Mentions & Backticks Discipline

Backticks signal "this is a literal you can copy-paste, not a phrase". When everything is backticked, nothing is: the signal becomes noise.

- Pick at most one entity type per sentence or paragraph to wrap in backticks, and use it consistently. Usually the one the reader needs to look up. Everything else stays plain.
- Long fully-qualified identifiers (type keys, FQNs, plugin keys) almost never need backticks. They are visually distinctive on their own. Treat them like proper nouns.
- In tables, do not use backticks at all. Tables are dense by nature; backticks make them denser.
- When in doubt, drop the backticks. Plain text is the default; backticks are the exception.
- Every mention of a class, method, or type carries its system in parentheses after the name: `DefaultOrderService` (Orders). This holds in prose, bullets, headings, and code-block lead-ins. It holds in a document about one system too: the reader arrives mid-document, and the platform and library types mixed into that document belong to other systems.
- Name the module or service the type lives in, not the umbrella product. A platform module is not the same system as the product code calling it, and collapsing the two is the ambiguity this rule exists to remove.
- A comma-separated run of same-system names takes one suffix, at the end of the run: DefaultOrderService, OrderRepository and OrderValidator (Orders).
- In tables, the system goes in its own column, or once in the column header. Never per cell, for the same density reason backticks are banned there.
- Anything the change introduces is marked new inside the same parenthetical: `DiscountCodeResolver` (Orders, new). Covers classes, methods, types and flag constants. Where the system already sits in a table column or header, the cell carries just (new).
- New means introduced by the change this document describes, so it applies to design docs, PR descriptions and review notes. A reference note describing shipped code carries no new markers, and the markers come out when the change lands.
- Do not repeat the marker in prose. Write DiscountCodeResolver (Orders, new), not the new DiscountCodeResolver (Orders, new).
# Parser Pitfalls

Load when a diagram fails to parse or render, or before using punctuation the core rules do not cover. Everything here is a syntax-level failure, not a styling choice.

## Flowchart node and edge labels

These break Mermaid silently or with a cryptic parse error.

- Use `Foo["..."]` for any label containing `<br/>`, `()`, `,`, `/`, `:`, or non-ASCII characters.
- Do not put `<br/>` inside fancy shapes. `[(...)]`, `((...))`, `{...}`, `[/...\]` all reject it.
  - Symptom: `Expecting CYLINDEREND ... got PE`, or similar.
  - Fix: switch to `Foo["multi<br/>line"]`.
- Do not put `{...}` set notation inside a stadium node, `Start([...])`.
  - Symptom: `Expecting STADIUMEND ... got DIAMOND_START`.
  - Fix: quote the whole label, or rephrase without curly braces.
- Do not use Unicode arrows (`→`, `←`, `↔`) or set glyphs (`∈`, `∋`, `∪`) inside unquoted labels.
  - Symptom: parse error pointing at the glyph.
  - Fix: replace with ASCII (`->`, `<-`, `--`), or quote the label.
- Edge labels (`A -->|text| B`) follow the same rules. Quote them if they contain anything beyond plain ASCII words.

## Sequence-diagram grammar

Sequence diagrams have a narrower grammar for `alt` / `else` / `loop` / `opt` block labels and for participant aliases. Most "svg element not in render tree" failures parse cleanly and then fail to render, and they trace back to these.

- Branch labels must be a plain quoted string. No embedded double quotes, no parens, no `==` or `!=` predicates, no commas. A Java-like condition such as `alt g.getId() == "dummy_id"  (C2C path)` parses and then fails at render time.
  - Bad: `alt g.getId() == "dummy_id"  (C2C path)`
  - Good: `alt "C2C path"`
  - Move the predicate into prose under the diagram, or into a `Note over ...` after the branch.
- Do not quote participant aliases. Mermaid renders the quotes verbatim inside the box, so `participant Export as "OrderExportService"` shows the quotes. Use `participant Export as OrderExportService` and rephrase any alias needing `/`, `,`, or parens into camelCase or hyphenated form.
  - To disambiguate, use the bracketed system suffix: `participant Export as OrderExportService [Orders]`.
  - Mixing quoted and unquoted aliases in one diagram has triggered renderer state bugs. Pick one style per diagram, unquoted by default.
- Never use a sequence keyword as a participant alias. The lexer is case-insensitive, so `Details`, `Link` or `Box` reads as the keyword, not an actor.
  - Symptom: `Expecting '+', '-', '()', 'ACTOR', got 'details'` on the first message naming the alias.
  - Keywords: `participant`, `actor`, `as`, `links`, `link`, `properties`, `details`, `box`, `end`, `loop`, `alt`, `else`, `opt`, `par`, `and`, `rect`, `critical`, `break`, `note`, `over`, `activate`, `deactivate`, `create`, `destroy`, `autonumber`, `title`.
  - Fix: qualify the alias, `FetchDetails` or `LinkSvc`. A keyword inside a longer alias is safe.
- Drop `(...)` and em dashes from unquoted message text. Either quote the whole label, `A->>B: "createGroup(name, ...)"`, or rewrite without parens, `A->>B: createGroup`. Em dashes inside notes can also confuse the layout phase; prefer full stops or commas.
- `<br/>` inside a participant alias is unreliable. It is safe inside a quoted `Note over ...` body. For a multi-line participant label, use a quoted alias and accept that some renderers collapse it.

## Stereotype notation in labels

UML stereotypes (`<<Interface>>`, `<<abstract>>`) use `<` and `>`, which the tokeniser reads as HTML angle brackets. The parser silently drops the label or throws a confusing `Expecting` error.

Fix: HTML-escape them. `&lt;&lt;Interface&gt;&gt;` works inside quoted rectangle labels and note text, in both flowcharts and sequence diagrams.

```
// parse error or silent drop:
A["MyClass <<Interface>>"]

// renders correctly:
A["MyClass &lt;&lt;Interface&gt;&gt;"]
```

## Forbidden characters in note and arrow-label text

The sequence-diagram tokeniser rejects several characters as `INVALID` inside note bodies (`Note over A: ...`, `Note right of A: ...`) and arrow message text (`A->>B: ...`). The error message is misleading: it points at the token after the offender. If the error lands just after one of these characters, that character is the bug.

| Char            | Why it breaks                                                                                      | Safe substitute                    |
|-----------------|----------------------------------------------------------------------------------------------------|------------------------------------|
| `;`             | Statement terminator, same role as a newline. The note ends mid-sentence and the rest throws INVALID | `,` or `.`                         |
| `'foo'`, paired | Read as a string literal, so its contents must be valid tokens. A single apostrophe, as in JEEs, is fine | drop the quotes, or use `[foo]` |
| backtick        | Code-fence character. Always rejected inside notes                                                  | drop entirely, or use `[ ]`        |
| `?`             | Not classified as a TXT character. Even a Kotlin nullable type such as String with a trailing question mark breaks | spell it out: nullable, optional |

Always safe in note and arrow text: letters, digits, spaces, `.` `,` `:` `(` `)` `/` `&` `+` `=` `-` `<br/>` `→` `←` `↔` and `@`. The flowchart-label restrictions above do not apply here.

## Diagnostic recipe

1. Count to the cited line inside the mermaid block, excluding the fence and any `%%{init}` directive.
2. Scan that line for `;`, paired `'...'`, a backtick, or `?`. Strip the first match found.
3. Re-parse. Repeat until clean. Fix one at a time: the error only ever fingers one.

## Defensive default

When in doubt, `Foo["label here"]`. Quoted rectangles accept almost anything and never surprise you.

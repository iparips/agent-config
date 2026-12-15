---
created: 2026-12-15
updated: 2026-12-15
---

# code-review Edits

Each edit replaces the named text whole. Lines are as read on 2026-12-15. The skill owns the names of the Skill Inputs variable and the tooling heading; sdd and every repo point at them.

## SKILL.md

Preflight (lines 21 to 26): retitle `## Preflight: Resolve Skill Inputs`, keep the paragraph, and append:

```markdown
Self-Review also reads two repo declarations, said once when absent and never a stop:

- `code-review.review_rules` - a Skill Inputs row naming the doc that holds the repo's review rules, as a path from the repo root with an optional `§ Heading`: what counts as a suppression, who approves one, and any review rule of the repo's own. Absent: no repo rules, and the Suppressions check is not applicable.
- `## Review Tooling` - a heading in the repo's AGENTS.md listing its tooling, one bullet each: Gate, the command a build must pass before it is reviewed, and Health report, where the repo has one. Absent: the Gate check is not applicable.
```

Glossary (after line 32), new entry:

```markdown
- Build Notes - the builder's section in the sdd review notes: the base commit, the gate that passed, and each departure from the design.
```

Self-Review steps (lines 52 to 57), replaced:

```markdown
1. Read [self-review-template.md](references/self-review-template.md) first. It defines the file shape and the checks to run.
2. Resolve the change folder: the spec folder for this branch's work, under the spec root the `sdd` skill resolves. Write the findings into its review notes, in the Build Review section the sdd skill's review notes format defines, rather than a file of their own. Never create a Reviews category for your own branch.
3. Resolve the change: from the base commit the Build Notes name to the working tree, or the branch's diff against its merge base where there are none.
4. Load the code-generation and code-unit-tests skills, with the language reference each names for the repo, before reading the code.
5. Treat the requirements and design docs in that folder as the spec. Read them, then the Build Notes, before the code.
6. Load text-generation before writing any file, and mermaid before the coverage flowchart.
7. Run every check in the template and record each result, passes included.
8. Write the test-coverage artefact beside the review notes, to the same `3-tests.md` spec the walkthrough uses. Coverage is the one section a self-review keeps in full, because the design doc cannot tell you what the tests actually reach.
```

Rules (line 64), replaced:

```markdown
- Produce a Review is a walkthrough and does not produce line-level rule violations; load code-generation and code-unit-tests there only for a rule-by-rule check the user asks for. Self-Review is the opposite: findings only, no narrative, every changed file checked against both.
```

## references/self-review-template.md

Line 3, "The reader is the author, who has" replaced with "The reader knows the change, and has".

Line 30, replaced: "Its number follows the sdd skill's numbering rules for a stage folder. When it splits, the folder is `test-coverage/`, and numbering starts on the files inside it."

Checks lead-in (line 39), replaced:

```markdown
Run every row. Most are diff-driven and mechanical, which is why they catch what the author's own eye slides over. Line moves is a judgement, made against the reader the code was meant to help.
```

Checks table (lines 41 to 46), four rows appended, the table re-padded:

| Check        | What it compares                                                                                                     |
| ------------ | -------------------------------------------------------------------------------------------------------------------- |
| Rules        | Every changed file against the code-generation and code-unit-tests skills                                            |
| Suppressions | Each suppression the diff adds, as the repo's review rules define one, against the answered decision naming its site |
| Line moves   | Each change that clears a gate or rule finding, against whether the code now reads more easily or only moved         |
| Gate         | The repo's gate command, run on the final tree, against a clean pass                                                 |

Rules, two bullets appended:

```markdown
- A fix that only moves lines is a finding: a function split into parts always called in sequence, a body moved to a helper with one caller and no name worth reading, a file split by line count rather than by job. Name what the fix should have made easier to read.
- A row the repo cannot support is not applicable, with the reason: Suppressions where it declares no review rules, Gate where no Review Tooling heading names one. Say it once, in the row.
```

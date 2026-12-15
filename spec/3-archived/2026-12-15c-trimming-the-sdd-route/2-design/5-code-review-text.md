---
created: 2026-12-15
updated: 2026-12-15
---

# code-review Edits

Self-Review takes the requirements alone as its spec where spec_folder holds no design doc. code-review never names sdd, so each edit says it in code-review's own terms. Each edit replaces the named text whole; lines are as read on 2026-12-15 at f7382cc.

## SKILL.md

Glossary, spec_folder (line 52): "the folder holding the requirements and design docs the branch was built from" becomes "the folder holding the requirements the branch was built from, and its design doc where one was written".

Glossary, Author's notes (line 54): "each departure from the design with its reason" becomes "each departure from the spec with its reason".

Self-Review step 5 (line 78), first sentence replaced:

```markdown
5. Treat the requirements and design docs in spec_folder as the spec, or the requirements alone where it holds no design doc.
```

Self-Review step 8 (line 81): "because the design doc cannot tell you" becomes "because the spec cannot tell you".

Rules (line 87): "because the local design doc is the spec" becomes "because spec_folder holds the spec".

## references/self-review-template.md

Line 3, second sentence replaced:

```markdown
The reader knows the change, and has the spec in spec_folder: the requirements, and the design doc where one was written.
```

Line 43, replaced:

```markdown
- Coverage is judged against the design doc's test plan, or the requirements' acceptance criteria where there is no design doc, as well as the branches in the code. A scenario the spec promised and no test covers is a gap even when every branch is green.
```

Checks table, lines 51 and 52: the Design delta row is renamed Spec delta, and both rows are replaced. Re-pad the whole table to its widest cell.

```markdown
| Spec delta        | Each decision in the design doc, or each change the requirements ask for where there is no design doc, against the code that implements it |
| Unrequested edits | Every changed line against what the spec actually needs                                                                                     |
```

Rules, line 62: "The design doc in the same folder is the spec, so a summary of it is duplication." becomes "spec_folder holds the spec, so a summary of it is duplication."

Rules, line 63: "If the design doc and the issue disagree" becomes "If the spec and the issue disagree".

## Not Changed

- Produce a Review fetches the issue for its spec and has no spec_folder, so a skipped design never reaches it.
- report-template.md names no design doc.

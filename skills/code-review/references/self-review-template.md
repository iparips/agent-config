# Self-Review Template

Shape of the self-review artefact: findings only. The reader knows the change, and has the spec in spec_folder: the requirements, and the design doc where one was written. Do not explain the change back to them.

## Section shape

The review goes in review_file, under its h2 heading. Where review_file already defines a verdict line or a finding shape, as a spec's review notes may, use that in place of the defaults below; the checks table and the sections after it hold either way.

The section opens with one line: the date and the verdict, ready or not ready. Then one h3 per finding, numbered, worst first:

```markdown
### Finding-1: Retry loop swallows the timeout

src/client/retry.ts:42 catches every error, so a timeout retries forever. Fix: rethrow TimeoutError before the retry.
```

After the findings:

```markdown
### Checks

| Check | Result |
|-------|--------|

### Open questions

- One line each, only where a finding has no fix yet.

### Pre-existing

- One line each. Named, not fixed.
```

## Test coverage

review_file is not the place for coverage. Write it as a file of its own beside review_file, `review-test-coverage.md`, following the `3-tests.md` spec in [report-template.md](report-template.md) exactly: the affected-class flowchart, one heading per affected production class and changed method, a pseudocode block per method with `[y]` `[n]` `[i]` markers on every branch, the tests that exercise it, and a Gaps callout. That spec owns the shape, including when to split into a folder; do not restate it here.

Its number follows the text-generation skill's Numbering rules for the folder it lands in. When it splits, the folder is `review-test-coverage/`, and numbering starts on the files inside it.

Two deltas for the self-review case:

- Load mermaid before the flowchart, as the external workflow does.
- Coverage is judged against the design doc's test plan, or the requirements' acceptance criteria where there is no design doc, as well as the branches in the code. A scenario the spec promised and no test covers is a gap even when every branch is green.

## Checks

Run every row. Most are diff-driven and mechanical, which is why they catch what the author's own eye slides over. Line moves is a judgement, made against the reader the code was meant to help.

| Check             | What it compares                                                                                                                                     |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| Spec delta        | Each decision in the design doc, or each change the requirements ask for where there is no design doc, against the code that implements it           |
| Unrequested edits | Every changed line against what the spec actually needs                                                                                              |
| New branch tests  | Each new branch against the test files in the same diff, per the coverage artefact                                                                   |
| Comments          | Each comment in a changed file, or about changed code, against the code it describes, per the Comments rule in [SKILL.md](../SKILL.md)               |
| Leftovers         | TODOs, debug logging, local-only paths, story numbers in comments                                                                                    |
| Rules             | Every changed file against the code_guidelines and unit_test_guidelines Skill Inputs                                                                 |
| Repo rules        | Each rule in the repo_review_rules doc, run against the diff and the final tree                                                                      |
| Suppressions      | Each suppression the diff adds, as the repo's review rules define one, against the answered decision naming its site                                 |
| Line moves        | Each finding the handoff to review lists as cleared, and each workaround shape in the diff, against whether the code reads more easily or only moved |
| Gate              | The repo's gate command, run on the final tree, against a clean pass                                                                                 |

## Rules

- Findings only. No narrative walkthrough, no sequence diagrams, no call graph, no spec-compliance section. spec_folder holds the spec, so a summary of it is duplication.
- Do not fetch the issue from the tracker. If the spec and the issue disagree, that is itself a finding.
- Order findings worst first, and number them so they can be quoted in a reply.
- Every finding names a file, a line, and a fix. One without a fix is an open question and belongs in that section instead.
- Record every check in the table, including passes and non-applicable rows. A silently skipped check reads as a pass.
- Never raise a finding against a line the change did not touch. The one exception is a comment the change made false. Pre-existing defects go in the Pre-existing section, named and left alone.
- If the findings list is empty, say so in one line and keep the checks table. An empty table is the only real failure state.
- A fix that only moves lines is a finding: a function split into parts always called in sequence, a body moved to a helper with one caller and no name worth reading, a file split by line count rather than by job. Name what the fix should have made easier to read.
- A finding fixed before its commit leaves no trace, so the handoff to review is the only list of them. Check each listed site, then look for the shapes above, and any function or file within a few lines of its limit, wherever the diff has them, listed or not.
- A row the repo cannot support is not applicable, with the reason: Repo rules and Suppressions where it declares no review rules, Gate where no Review Tooling heading names one. Say it once, in the row.

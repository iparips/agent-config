# Unit Tests Format

The design doc's unit tests. One entry per production method the design changes.
The checks a person runs by hand live in `4-acceptance-criteria.md`, per
[../requirements/acceptance-criteria-format.md](../requirements/acceptance-criteria-format.md).

Same shape as the test-coverage artefact the code-review skill specs, minus the `[y]`
`[n]` `[i]` coverage markers. There is no code yet to mark.

## Shape

- One heading per production method, not per test class.
- Inline in the design doc: `### ClassName.methodName`, since the plan is itself
  a `##` section.
- In a broken-out file: `## ClassName`, then `### methodName` under it.
- Under each method, in order: a pseudocode block, then a test outline.

Pseudocode is the logic the tests assert against, taken from the design, not copied
Java. Keep it to the branches and calls that matter.

## Test Outline

A fenced `text` block, one line per condition or case, two-space indent per level. No
`describe(` or `it(` prefixes: a condition is a line with children, a case is a leaf.

- Open with the preconditions. Cover the primary success path and each failure path.
- Nest a further level for a precondition that would otherwise repeat in every leaf.
- A leaf states observable behaviour, not the method name: warns and continues, not
  testApplyDiscounts.
- Include the unrelated exception types that share a touched catch block, asserting
  the change leaves them alone.

Example:

```text
discount code unknown to the store
  adds a checkout warning naming the code
  prices the remaining items
every code resolves
  prices the order with no warnings
price calculator fails
  propagates its IllegalStateException
```

## Breaking It Out

Inline under the design doc's `## Unit tests` heading is the default.

When the test plan would push the design doc past 120 lines, write it to
`<next-prefix>-unit-tests.md` in the story directory instead, leaving one pointer
line under the design doc's heading. Do this while authoring the design; it
needs no ask. Numbering follows [../artifacts-directory.md](../artifacts-directory.md).

Once broken out, it stays broken out. Do not fold it back when the design shrinks.

If that file later passes 120 lines itself, split it into a `unit-tests/` folder with
a `1-index.md` and numbered sub-files, one per class. The folder is named unit-tests,
never test-coverage: coverage is what the code-review skill judges after the code
exists, and this artefact is the plan written before it. The split itself follows the
text-generation skill, which drops the prefix from the folder and keeps it on the
files.
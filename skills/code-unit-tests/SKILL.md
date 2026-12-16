---
name: code-unit-tests
description: >
  Unit test conventions for any language: choosing test cases and branch coverage, naming, test
  structure, builders, mocking and verification discipline, and assertion shape. MUST load when
  writing, modifying, or reviewing unit tests: any *Test.java, *Test.kt, *IT.java, *.test.ts,
  *.spec.ts, "write tests for", "add a test", "cover this branch", "scaffold a new test". The
  rules are language-independent; read references/java.md for JUnit, Mockito and AssertJ, and
  references/typescript.md for Vitest. Composes with code-generation, which owns the shape of
  the code under test and of the test code itself.
---

# Unit Tests

Conventions an agent will not pick by default, ordered by when you need them: choosing cases, then structure, then mocking, then assertions. Every rule holds in any language; the mechanics live in the references.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- code-generation - the shape of the code under test and of the test code itself.

## Workflows

### Writing Tests

Triggers: "write tests for", "add a test", "cover this branch", a new or changed test file.

1. List every scenario as a test outline before writing any test, one line per branch.
2. Write one test per outline line, in Arrange, Act, Assert order.
3. Before finishing, check that breaking one branch fails exactly one test.

## Rules

### Choosing test cases

- One test per branch. Do not cover the same branch twice: when one line breaks, exactly one test should fail.
- Data variation is not a branch. Two tests that differ only in the value passed to the same straight-line path are one test.
- Do not test unchanged code, or states the caller can no longer produce. A test for an unreachable input asserts a fiction.
- Assert only what the branch changes. Split assertions across tests so a single broken branch fails one test.

### Naming and structure

- Name a test for its action, outcome and context: does X when Y. Never a test or should prefix. Name the specific rule when a method has several validations, not just "when invalid".
- Nest groups by execution context: the unit under test, then the precondition, then further subdivision only for complex scenarios.
- Arrange, act and assert, separated by blank lines when any section spans more than one statement.
- Shared setup lives at the level where every test beneath it needs it. A group with one test inlines its setup.

### Builders

- A builder hides only what the assertion ignores. A field the assertion depends on belongs at the call site, even when it never varies, because the reader has to see where the asserted value came from.
- When every field matters to the assertion, the builder aliases the constructor. Build inline and delete it.
- Never use a builder in an assertion. Expected values are plain objects, so what is expected is explicit.
- To vary one more field, add a defaulted parameter to the builder rather than a second inline object.

### Mocking and verification

- Mock services, stores and managers. Use real instances for records and value objects, so a missing method surfaces as a compile error, not a stub.
- Stub loosely, verify strictly. A wildcard matcher is fine in a stub, never in a verification.
- Verify interactions before asserting results.
- Capture an awkward argument and assert on it rather than skipping the verification.

### Assertions

- Assert the whole shape, so an unexpected key or element fails the test: deep equality on objects and collections, identity on primitives and references.
- A single-element collection is asserted as one element, not as size 1 plus an index.
- An empty collection is asserted as empty, not as size 0.

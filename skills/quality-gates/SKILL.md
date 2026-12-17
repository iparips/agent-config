---
name: quality-gates
description: >
  The quality gates a TypeScript repo's build runs, locally and in CI, per tyto-code-health (https://github.com/iparips/tyto-code-health-js): ESLint with the recommended config, fallow, Vitest coverage with the coverage gate, the code health report beside the build, and a pinned Bun. Use to check a repo against that standard, to set the gates up, and to fix what they find once switched on without loosening any of them. Triggers: "check the quality gates", "check the build pipeline", "does this repo meet the tyto standard", "set up the quality gates", "set up the build pipeline", "mirror tyto's quality setup", "adopt the quality gates", "fix the gate findings", "make the build pass the gates".
---

# Quality Gates

The build pipeline every TypeScript repo runs, taken from obsidian-tyto. tyto-code-health owns the standard: docs/quality-gates.md says what each gate fails on and how CI runs them, docs/eslint-config.md owns the ESLint config, and samples/ holds the files to copy.

## Dependencies

Composed with these, each loaded where a workflow step names it. The skill restates none of their rules.

- code-generation - every source change a gate finding needs.
- code-unit-tests - every test written or split to close a gap.
- text-generation - every doc the setup touches.

## Glossary

- Gate - a check that fails the build: typecheck, the tests with the coverage gate, ESLint, fallow. Prettier and the code health report are not gates.
- The standard - docs/quality-gates.md and docs/eslint-config.md in tyto-code-health, with its samples/. Read them from node_modules/tyto-code-health where the repo installs the package, otherwise from the latest tag of the repo in the description.
- Baseline - the test count and coverage summary at the commit before the work, measured from a copy of that commit, never from memory.

## Workflows

### Check The Quality Gates

Triggers: "check the quality gates", "check the build pipeline", "does this repo meet the tyto standard".

1. Where the repo does not install tyto-code-health, add it as a dev dependency at the latest tag of the repo in the description.
2. Run `tyto-code-health --assess-settings` from the repo root, and read settings-assessment.md in the report's output folder. It checks each gate is wired, setting by setting, and runs none.
3. Run `verify`, or each gate script that exists where there is none, so a gate that is wired but failing reports as failing.
4. Report the assessment's counts and recommendations, then the count of findings each failing gate raised, the size of the adoption work. Change nothing beyond the install.

### Set Up And Adopt The Quality Gates

Triggers: "set up the quality gates", "set up the build pipeline", "mirror tyto's quality setup", "adopt the quality gates", "fix the gate findings", "make the build pass the gates".

Read [references/adoption-workflow.md](references/adoption-workflow.md) before the first step, and follow it.

## Rules

- A gate is never weakened to pass. No rule turned off or loosened, no threshold lowered, no `eslint-disable` or `fallow-ignore` comment, no file added to an ignore list to escape a finding. A finding that truly cannot be fixed stops the work: name it and say why.
- Fixes are refactors. Behaviour stays the same, the existing tests pass unchanged in what they assert, and coverage never drops below the baseline.
- Code fallow reports as unused is deleted, or unexported where its own file uses it, never given a test to keep it alive.
- A branch the coverage gate reports that no input can reach is removed from the code, not covered by a contrived test.
- A repo that differs from the standard on purpose, such as one with no src folder, keeps its difference rather than being reshaped to fit the sample. Record it in `gates` in report.config.mjs with the reason, so the assessment reads it as left out. A `gates` entry records a reason the repo already had, never a way past a finding.

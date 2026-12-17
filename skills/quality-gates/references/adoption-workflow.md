# Adoption Workflow

Steps for Set Up And Adopt The Quality Gates in [SKILL.md](../SKILL.md). The standard owns what each file holds; these steps say in what order to bring a repo to it.

## Setting Up

1. Run Check The Quality Gates first, and work from its gaps.
2. Measure the baseline: run the tests with coverage on a copy of HEAD, outside the checkout, and record the test count and the coverage summary.
3. Add what is missing, per the standard's Adopting It sections: the ESLint config, the dev dependencies at the package's versions, the samples, the scripts, the Bun pin and the CI workflow. Keep the repo's own release steps in its workflow.
4. Update the repo's contributor and agent docs where they name the old build command, so `verify` is the one command they give.
5. Run each gate once and count its findings. Where the total is more than one session's work, report the counts per gate and file, and let the user pick the order before fixing anything.

## Fixing The Findings

Fix one gate at a time, in this order, running the full test suite after each:

1. ESLint. Its fixes move and rename code, which changes what fallow and coverage see.
2. fallow. Delete or unexport what it reports as unused before any test is written, so no test is written for dead code.
3. The coverage gate. Write the missing tests, one test per branch, mocking the services the file calls.

After the last gate:

1. Run `verify`, then the report, and confirm both pass.
2. Compare against the baseline: the test count may rise, coverage may not fall.
3. Propose commits that each still build: the dead-code removals, the new tests, then the gates and their config last, so no commit fails a gate it switches on. Say what each holds.

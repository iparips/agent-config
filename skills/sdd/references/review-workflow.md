# Review A Stage

The steps of ../SKILL.md § Review A Stage, shared by every stage's review. What each review checks is in its own section below. A stage's author never runs its review, since they read what they meant, not what is written.

1. Read [review-notes-format.md](review-notes-format.md), which owns the shape every finding is written in, then run the reviewer.
   - Project, requirements or design: start a reviewer in a subagent with [review-prompt.md](review-prompt.md), its placeholders filled and nothing else added.
   - Build, where this session wrote it: hand over per ../SKILL.md § Rules, and stop here.
   - Build, in its review session: run the `<build_reviewer>` workflow, passing the spec folder as its spec_folder and `3-build/review.md` under a Build Review heading as its review_file, with the review notes' finding shape as the one that file defines. It writes the findings and `3-build/review-test-coverage.md`, and reads `3-build/handoff-to-review.md` before the code.
2. Verify each finding before acting on it, since a reviewer's mistakes come back as confident as its findings. Fix the real ones, in the spec or, for a build, the code. Park any that only the user can settle as a blocking decision in the stage's `decisions.md`, or, for a build, its build spec's decisions file.
3. One round is the review. Do not run the reviewer again unless the user asks. Where a fix changed the spec's shape enough to want a second read, recommend one in the report and say why.
4. For a build, run the repo's gate after the last fix. A fix that breaks it is not done.
5. Record each finding's outcome in the stage folder's `review.md` and the review table in `index.md`, per [index-format.md](index-format.md) § Status. Every finding ends fixed, rejected or parked; none is left open.
6. For a build, write `3-build/pr-description.md` per [3-build/pr-description-format.md](3-build/pr-description-format.md), then commit the fixes and the spec files this session wrote, in one commit, so the report leaves a clean checkout.
7. For a build the review found ready, push the feature's branch and open a pull request against the default branch, its title and body taken from `3-build/pr-description.md`. Where a finding is parked, push nothing: the pull request waits for the user's answer. Where the repo's host has no command to open one, push the branch and say so.
8. Report the verdict, what the review found, and what you fixed, rejected or parked; for a build, also the pull request's link and the checks in `1-requirements/acceptance-criteria.md` left for the user. Do not end a stage without this report.
9. Once the fixes are in, the stage is ready unless a finding is parked for the user or a fix could not be made. Then the stage stops at the report: no next stage and no handover until the user settles what is left.

## What Each Review Checks

### Review Project

Runs once per section with a cold review: requirements with the motivation, architecture, and delivery plan. A subagent runs [the checklist](project/review-checklist.md), with the section's folder as its spec folder. The notes go in that section's own `review.md`, its findings numbered Proj-1 on across the project. The user reviews the section after the fixes, per [project/workflow.md](project/workflow.md) § The Review Points.

### Review Requirements

Checks the requirements against the story and [requirements-format.md](1-requirements/requirements-format.md), and the acceptance criteria against [their format](1-requirements/acceptance-criteria-format.md). It also checks that the scope leaves no reading open, no decision is blocking, and every file follows the text-generation skill. A subagent runs [the checklist](1-requirements/review-checklist.md).

### Review Design

Checks that a fresh session could build from the spec files alone: every new interface, construction site, test and build step named, no decision blocking, and every file following the text-generation skill. A subagent runs [the checklist](2-design/review-checklist.md).

### Review Build

Checks the code and tests against the user's `<code_guidelines>` and `<unit_test_guidelines>`, and the repo's `<repo_review_rules>` on top. It also checks that no quality-check ignore went in without a user decision, and that each quality-check fix resolves its finding rather than only quieting the check. `<build_reviewer>` runs these, as the default reviewer's Rules, Repo rules, Suppressions and Line moves checks, and writes its report per the code-review skill. It runs in a session of its own.

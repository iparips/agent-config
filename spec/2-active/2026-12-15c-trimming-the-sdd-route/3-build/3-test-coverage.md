---
created: 2026-12-15
updated: 2026-12-15
---

# Test Coverage: Trimming The Sdd Route

No automated tests reach this change: every edit is skill text, and agent-config has no test suite. Coverage is the design's paper runs in [../2-design/6-unit-tests.md](../2-design/6-unit-tests.md), re-walked by this review against the built text, plus the acceptance criteria left for the user.

Legend: [y] checked directly, [n] not checked, [i] checked indirectly.

## Affected Files And Changed Sections

```mermaid
flowchart LR
    Sdd["SKILL.md [sdd]<br/>Responsibility: owns the glossary, the triggers and the stop rule"]
    Size["feature-size.md [sdd, new]<br/>Responsibility: owns the one size scale and its two thresholds"]
    Req["1-requirements/workflow.md [sdd]<br/>Responsibility: sizes the feature and routes on the answer"]
    Build["3-build/build-workflow.md [sdd]<br/>Responsibility: follows the build spec and stops when it outgrows small"]
    Review["review-workflow.md [sdd]<br/>Responsibility: parks a build finding in the build spec's decisions file"]
    Notes["review-notes-format.md [sdd]<br/>Responsibility: owns Build Notes and the skipped index value"]
    CodeReview["SKILL.md [code-review]<br/>Responsibility: owns Self-Review's spec"]
    Template["self-review-template.md [code-review]<br/>Responsibility: owns the Spec delta check and coverage basis"]

    Sdd --> Size
    Req --> Size
    Req --> Notes
    Req --> Build
    Build --> Notes
    Review --> CodeReview
    CodeReview --> Template
```

Arrows: uses-relationship (client to supplier).

## sdd

### Write Requirements, sizing and routing

```text
step 6 sizes on feature-size.md
  [y] small: one line suggests skipping the design and its review, then waits   (workflow.md step 6, SKILL.md Rules)
  [y] the build's review is never offered for skipping                          (feature-size.md Small bullet)
  [y] doubtful size rounds up to simple, so no suggestion                       (feature-size.md lead)
  [y] two skills fail Simple's package test, so complex and handed over         (feature-size.md table, step 8)
step 8 routes on the size the review's fixes left
  [y] small with a yes: Design row marked skipped, Build runs here              (step 8, review-notes-format.md)
  [y] small with a no, or simple: Write Design runs here                        (step 8)
  [y] review fixes leave a choice open: simple, so Design is never skipped      (step 8 first sentence)
```

### Build, with the design skipped

```text
[y] Build trigger matches a small feature's reviewed requirements               (SKILL.md Build triggers)
step 2 order
  [y] the requirements' In Scope list, top to bottom, bullets folded to pass    (build-workflow.md step 2)
  [y] with a design, the design's build order as before
step 3 a choice nobody made
  [y] with a design: 2-design/decisions.md as before
  [y] design skipped: defers to step 4                                          (step 3, third sentence)
step 4 outgrows small
  [y] stops, says so, sets the Design row back to no, runs Write Design         (step 4)
  [n] the Write Design that follows: complex, so its step 8 hands the build to a fresh session
step 6 Build Notes
  [y] departures from the build spec, "No departures." when it was followed    (review-notes-format.md)
```

Gaps: the paper run stops at "runs Write Design". A design-less build that spreads to a second package is complex by feature-size.md, so Write Design step 8 hands over with both build prompts rather than building on in place. The text supports it, but no paper run walked it.

### Write Implementation Prompt

```text
[y] design skipped per index: writes the build prompts                          (SKILL.md trigger text)
[y] design owed: points to the design prompt, as before
```

## code-review

### Self-Review spec and checks

```text
spec_folder with no design doc
  [y] step 5 takes the requirements alone as the spec                           (SKILL.md step 5)
  [y] coverage judged against the acceptance criteria                           (template, coverage deltas)
  [y] Spec delta compares each asked-for change with the code                   (template checks table)
  [y] a parked finding goes to 1-requirements/decisions.md                      (review-workflow.md step 2, decisions-file-format.md)
spec_folder with a design doc
  [y] every check reads as before, the row named Spec delta
  [i] this review ran on it                                                     (this spec has a design)
[y] no "Design delta" left in skills/                                           (grep)
```

## Acceptance Criteria

All five checks in [../1-requirements/2-acceptance-criteria.md](../1-requirements/2-acceptance-criteria.md) need a fresh session on the installed skill.

```text
[n] a small feature gets a one-line skip suggestion
[n] nothing is skipped without a yes
[n] the build's review still runs on a trimmed route
[n] a build that outgrows its size writes the skipped design
[n] the index tells a skipped stage from one still owed
```

Gaps: all five are left for the user, as the design planned.

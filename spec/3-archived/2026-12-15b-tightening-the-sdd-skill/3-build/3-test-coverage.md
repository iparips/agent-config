---
created: 2026-12-15
updated: 2026-12-15
---

# Test Coverage

The build edits skill files, not code, so no automated test reaches any changed rule. Coverage rests on the five hand checks in [../1-requirements/6-acceptance-criteria.md](../1-requirements/6-acceptance-criteria.md), all still to run, plus the build prompt's link and length check, which passes.

Legend: [y] covered directly, [n] not covered, [i] indirect or incidental. A "method" below is a skill rule an agent executes; a "test" is an acceptance check run in a fresh session.

## Affected Files And Changed Rules

```mermaid
flowchart LR
    Skill["SKILL.md [sdd]<br/>Changed: Rules, Glossary, Preflight, Review A Stage routing"]
    Review["review-workflow.md [sdd, new]<br/>Changed: build commit step, handover guard"]
    Decisions["decisions-file-format.md [sdd]<br/>Changed: default at end of stage, build default"]
    Build["build-workflow.md [sdd]<br/>Changed: review prompt fallback, no-prompt reading order"]
    Design["2-design/workflow.md [sdd]<br/>Changed: index step, prompt spent"]
    Formats["design-format.md, unit-tests-format.md [sdd]<br/>Changed: construction sites, test file, stale-doc text"]
    Global["AGENTS.global.md [agent-config]<br/>Changed: three commit points"]

    Skill --> Review
    Skill --> Decisions
    Skill --> Build
    Skill --> Design
    Design --> Formats
    Review --> Global
    Build --> Global
```

Arrows: uses-relationship (client to supplier).

## decisions-file-format.md

### Unanswered non-blocking decision (F1, D1, D5)

```text
resolveOpenDecision(decision, stage)
  [n] if user still talking decisions through -> stays [open]
  [n] if user says go on to review -> resolved, Taken by default, dated
  [n] if raised during a build -> takes recommendation at once, flagged in report
```

- Acceptance: A skipped decision stays open until the user moves on

Gaps: the build path (D5) has no acceptance check. This build exercised it once, D7, which reads as the rule says.

## SKILL.md Write Requirements

### Design prompt trigger (F6)

```text
onTrigger("write a design prompt")
  [n] enter Write Requirements at step 8
  [n] write 2-design/prompt.md whatever the size
  [n] hand over per Rules: commit spec folder, start design session
  [n] rewrite no requirements file
```

- Acceptance: A request for a design prompt writes only the prompt

Gaps: none beyond the check being unrun.

## design-format.md, unit-tests-format.md, 2-design/workflow.md

### Asks behind the four design checks (F4)

```text
writeDesign()
  [n] New interfaces lists each construction site of a changed constructor
  [n] each unit-test heading names its test file
  [n] supporting sections carry replacement text for stale docs
  [n] step 5 marks 2-design/prompt.md spent in index.md
```

- Acceptance: The design review stops reporting the four known gaps

Gaps: none beyond the check being unrun.

## build-workflow.md

### Review prompt fallback and handover (F5, F15, Build-1)

```text
finishBuild()
  [n] if no 3-build/review-prompt.md -> write it
  [n] commit spec folder alone
  [n] start review session on review-prompt.md
```

- Acceptance: A build started in a later session still gets its review

Gaps: the commit step had no home for a simple build until Build-1's fix.

## review-workflow.md

### Review session commits (F2, D2)

```text
reviewBuild()
  [i] if this session wrote the build -> hand over, stop
  [i] run build_reviewer, verify, fix
  [i] commit fixes and spec files in one commit
```

- Acceptance: The review session leaves a clean checkout
- This review session ran the path itself, so the last two lines are exercised incidentally.

Gaps: the guard against a builder reviewing its own build (F10) has no acceptance check.

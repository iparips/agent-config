---
created: 2026-12-15
updated: 2026-12-15
---

# Test Coverage: Reviewing A Build

No automated tests reach this change: every edit is skill text, and agent-config has no test suite. Coverage is the design's hand-run checks, re-run by the review, plus the acceptance criteria deferred to the next obsidian-tyto build.

Legend: [y] checked directly, [n] not checked, [i] checked indirectly.

## Affected Files And Changed Sections

```mermaid
flowchart LR
    Sdd["SKILL.md [sdd]<br/>Responsibility: owns when the build review runs and who runs it"]
    Prompt["prompt-format.md [sdd]<br/>Responsibility: names the builder's handover"]
    ReviewPrompt["review-prompt-format.md [sdd, new]<br/>Responsibility: starts the build's review session"]
    Notes["review-notes-format.md [sdd]<br/>Responsibility: defines Build Notes and Build Review"]
    CodeReview["SKILL.md [code-review]<br/>Responsibility: owns Self-Review's steps and repo declarations"]
    Template["self-review-template.md [code-review]<br/>Responsibility: owns the checks table"]
    Tyto["AGENTS.md [obsidian-tyto]<br/>Responsibility: declares the repo's review rules and tooling"]

    Sdd --> ReviewPrompt
    Sdd --> Notes
    Sdd --> CodeReview
    Prompt --> Notes
    CodeReview --> Template
    CodeReview --> Tyto
```

Arrows: uses-relationship (client to supplier).

## sdd

### Review A Stage, handover and build prompt

```text
build gate passes
  [y] builder writes Build Notes, commits spec folder, starts Build Review tab   (prompt-format.md item 7, SKILL.md step 1)
  [y] no builder self-review named anywhere in skills/sdd                       (grep -rni self-review skills/sdd)
review session
  [y] runs Self-Review in place of step 2, then steps 3 to 7                    (SKILL.md step 1)
  [y] prompt matches the design's format text verbatim                          (diff against 2-design/3-review-prompt-format.md)
  [i] review session runs end to end on a real build                            (this review is the first run)
simple feature
  [y] its own session writes review-prompt.md and hands over                    (SKILL.md Write Design step 7)
  [n] a simple feature run through it
```

- Re-run by this review: the grep, the verbatim diff, and every relative link in review-prompt-format.md.

Gaps: no simple feature has run the new handover. Acceptance criteria cover only an obsidian-tyto build.

## code-review

### Self-Review steps and checks

```text
preflight
  [y] reads code-review.review_rules; absent means Suppressions not applicable
  [y] reads Review Tooling; absent means Gate not applicable                    (agent-config: both absent, rows marked so)
  [y] names match 6-obsidian-tyto-text.md exactly
resolve change
  [y] base commit from Build Notes to working tree                              (this review diffed 3cca446 to the tree)
  [i] merge-base fallback with no Build Notes
checks table
  [y] Rules, Suppressions, Line moves, Gate rows each appear once
```

Gaps: the merge-base fallback was not exercised. Suppressions and Gate have only run as not applicable, until an obsidian-tyto build reviews them.

## obsidian-tyto

### AGENTS.md declarations

```text
  [y] Skill Inputs row points at the suppression section, which exists
  [y] Review Tooling sits after Build, before the suppression section
  [y] stale self-review line now names the build review
```

Gaps: none beyond the deferred acceptance criteria.

---
created: 2026-12-15
updated: 2026-12-15
---

# Review: Design

## Design Review

2026-12-15. Reviewer's verdict: not ready, on stale text and a checkable assumption. Seven findings fixed, Des-1 in part, and one rejected. Ready for build.

### Des-1: Tab title breaks the stage-first title rule [fixed]

AGENTS.global.md lines 66 to 69 and new-agent-tab lines 27 to 29 say a title opens with its sdd stage; Review - spec does not. The reviewer also called the subagent exception at AGENTS.global.md lines 51 to 53 stale, which it is not: requirements and design reviews still use a subagent.

Fixed: D11 titles the tab Build Review - spec, so neither file changes. The subagent part is rejected.

### Des-2: sdd text the design left stale [fixed]

SKILL.md line 33 says a simple feature's stages run in one session, and line 75 has a stage hand over only after its review. The appended handover sentence also said the review prompt is always written with the build prompt, contradicting Write Design step 7.

Fixed: 4-sdd-text.md now edits line 33 and replaces the appended sentence with one covering both kinds of build.

### Des-3: The one-tab assumption was checkable [fixed]

new-agent-tab lines 46 to 49 guard against two sessions editing one tree. The builder idles after its handover, so only one session edits.

Fixed: 2-design.md settles it under How The Review Session Starts, and the assumption is gone from 7-decisions.md.

### Des-4: The same assumption in the requirements decisions [fixed]

Fixed: removed from 1-requirements/3-decisions.md, as checked.

### Des-5: Build steps 2 and 3 contradict each other between them [fixed]

The build prompt format would say no self-review while Review A Stage still ran one. Fixed: the two are one step.

### Des-6: The design session closed D7 to D10 itself [rejected]

The design prompt leaves "any decision the design raises" to the design session. Rejected: 7-decisions.md line 8 now says what the prompt granted. The report names D8 for the user to confirm, since it adds a tab to every simple feature.

### Des-7: The new artifacts-directory sentence had the wrong files [fixed]

At handover a build stage also holds review.md with the Build Notes. Fixed: the replacement sentence for line 45 says so.

### Des-8: The tooling heading drops lint:fallow [fixed]

verify runs lint:fallow (obsidian-tyto package.json line 12). Fixed: 1-requirements.md In Scope now says the gate needs no separate entry.

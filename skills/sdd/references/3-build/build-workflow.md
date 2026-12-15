# Build

The steps of ../../SKILL.md § Build: the code the design specifies, one green commit at a time, ending at a handover to a review session. The build prompt, where there is one, gives the reading order and the claims to verify; a simple feature has none, and reads the design in its build order. This file gives everything that holds for every build.

1. Load `<code_guidelines>` and `<unit_test_guidelines>`, where set, with any language reference each names for the repo, and read the repo conventions the prompt names, or the repo's AGENTS.md where there is no prompt. Read the repo's review rules too, the doc `code-review.review_rules` names, where it is set: the review checks the build against them.
2. Follow the design's build order, one commit per step. Read each design file when the commit naming it comes up, not before. Each commit passes the repo's gate on its own; ../../SKILL.md § Preflight says where a repo names it, and what to do where it names none.
3. Where the spec is wrong, including a claim a prompt named for verifying that no longer holds, fix it in the spec's own design files and say so in the report, rather than building around it. A choice the design never made goes to `2-design/decisions.md` per [../decisions-file-format.md](../decisions-file-format.md). A blocking one stops the build. A non-blocking one takes its recommendation, recorded as taken by default, and the build goes on.
4. Write no suppression of a gate finding that the repo's review rules do not allow. Where no genuine fix exists, stop and ask.
5. Once the last commit's gate passes, write the Build Notes section of `3-build/review.md` per [../review-notes-format.md](../review-notes-format.md).
6. Where the spec has no `3-build/review-prompt.md`, write it per [review-prompt-format.md](review-prompt-format.md). Then hand over per ../../SKILL.md § Rules.
7. Report the commits made, the departures, each decision taken by default, for the user to overturn, and the end-to-end checks in `1-requirements/acceptance-criteria.md` left for the user.

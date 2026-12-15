# Build

The steps of ../../SKILL.md § Build: the code the design specifies, one green commit at a time, ending at a handover to a review session. The build prompt gives the reading order and the claims to verify; this file gives everything that holds for every build.

1. Load `<code_guidelines>` and `<unit_test_guidelines>`, where set, with any language reference each names for the repo, and read the repo conventions the prompt names. Read the repo's review rules too, the doc its `code-review.review_rules` row names, where it has one: the review checks the build against them.
2. Verify each claim about the code the prompt names before relying on it. A claim that no longer holds is a wrong spec, step 4.
3. Follow the design's build order, one commit per step. Read each design file when the commit naming it comes up, not before. Each commit passes the repo's gate, the Gate its AGENTS.md `## Review Tooling` heading names, on its own.
4. Where the spec is wrong, fix it in the spec's own design files and say so in the report, rather than building around it. A choice the design never made goes to `2-design/decisions.md` per [../decisions-file-format.md](../decisions-file-format.md), and stops the build only if it is blocking.
5. Write no suppression of a gate finding that the repo's review rules do not allow. Where no genuine fix exists, stop and ask.
6. Once the last commit's gate passes, write the Build Notes section of `3-build/review.md` per [../review-notes-format.md](../review-notes-format.md): the base commit, the gate that passed, and each departure from the design with its reason.
7. Commit the spec folder alone, then start the review session on `3-build/review-prompt.md`, titled `Build Review - <spec>`, per ../../SKILL.md § Rules. Run no review of your own: the review session reads the build cold.
8. Report the commits made, the departures, and the end-to-end checks in `1-requirements/acceptance-criteria.md` left for the user. The handover is this session's last act: change nothing in the checkout after it.

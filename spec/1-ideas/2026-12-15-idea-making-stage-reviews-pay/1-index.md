# Making Stage Reviews Pay

Discovery: how much the sdd skill's subagent reviews of requirements and design are worth, judged from what they found on obsidian-tyto, and what would raise the signal and cut the noise.

- [2-evidence.md](2-evidence.md) - the reviews read, the tally of findings by kind, and the recurring findings
- [3-findings.md](3-findings.md) - what the tally says about the reviews' value and where the noise comes from
- [4-recommendations.md](4-recommendations.md) - ten changes to the sdd skill, ranked by expected effect, with the open questions

## Verdict

The reviews pay. Of 204 findings in 26 rounds, about one in five would have broken the build, CI or the shipped plugin, or sent the design the wrong way. Only 8 were rejected as wrong, so the reviewer is precise.

The noise is not false findings. It is low-stakes true findings: about 30% are housekeeping, such as an index linking a file not yet written, a drifted line number or a stale count. Much of it is mechanical, or caused by the skill's own rules, and can leave the review entirely.

## Scope

Sources, all in obsidian-tyto's docs/spec:

- 2-active: 2026-12-14b-fixing-report-findings (requirements, three rounds, and five sub-spec designs), 2026-12-15b-code-health-report-library, 2026-12-15c-judging-a-branch-against-the-skill
- 3-archived: 2026-12-10b, 2026-12-10c, 2026-12-10d, 2026-12-13, 2026-12-14 and 2026-12-15 specs, the ones with recorded reviews
- Build reviews of the same specs, read only to see which defects the earlier reviews let through

Not measured: what a review costs in tokens or wall time. The review notes do not record it.

## Status

Discovery only. No skill file has changed. The next step is the user choosing which recommendations to take into a requirements stage.

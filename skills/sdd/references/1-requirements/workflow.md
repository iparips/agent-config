# Write Requirements

The steps of ../../SKILL.md § Write Requirements. Read first: [requirements-format.md](requirements-format.md), [acceptance-criteria-format.md](acceptance-criteria-format.md) and [../decisions-file-format.md](../decisions-file-format.md).

An existing requirements file is the source. The user often pastes issue text into it, so read the tracker only on an explicit fetch, or when there is no file and no pasted content. When a file exists but looks thin, say what appears missing and ask before fetching.

1. Where the spec does not exist yet, create it under the spec root, per ../../SKILL.md § Rules: its folder, its stage folders, and `index.md` carrying the review status table, per [../review-notes-format.md](../review-notes-format.md). Where `sdd.work_categories` is set, pick the category too, per [../artifacts-directory.md](../artifacts-directory.md).
2. Only on an explicit fetch: run the `fetch` command from `issues.fetch_command` with the issue key substituted, directly, without loading a routing skill.
3. Write or reshape `1-requirements/requirements.md`. Add nothing the story does not carry.
4. Write the open decisions and the assumptions into `1-requirements/decisions.md`. Where any decision is open, stop for the user's answers, per Rules.
5. Write `1-requirements/acceptance-criteria.md`, starting from any criteria the story carries.
6. Size the feature against the glossary's test for a simple one. Say which it is, and why, in one line.
7. Run Review A Stage for requirements.
8. Simple: go straight on to Write Design in this session. Complex, or a request for the design prompt alone, whatever the size: hand over per Rules, writing `2-design/prompt.md` per [../2-design/prompt-format.md](../2-design/prompt-format.md). The context that knows which decisions are open and which code claims are worth re-checking is this session's, and it dies with it.

# Write Requirements

The steps of ../../SKILL.md § Write Requirements. Read first: [requirements-format.md](requirements-format.md), [acceptance-criteria-format.md](acceptance-criteria-format.md) and [../decisions-file-format.md](../decisions-file-format.md).

An existing requirements file is the source. The user often pastes issue text into it, so read the tracker only on an explicit fetch, or when there is no file and no pasted content. When a file exists but looks thin, say what appears missing and ask before fetching.

1. Where the spec does not exist yet, create its branch per ../../SKILL.md § Rules, then create the spec per [../artifacts-directory.md](../artifacts-directory.md): its folder under the spec root, its stage folders, and `index.md` carrying its `## Status` section, per [../index-format.md](../index-format.md). Where `sdd.work_categories` is set, pick the category too.
2. Only on an explicit fetch: run `issues.fetch_command` with the issue key substituted, directly, without loading a routing skill.
3. Write or reshape `1-requirements/requirements.md`. Add nothing the story does not carry.
4. Write the open decisions and the assumptions into `1-requirements/decisions.md`. Where any decision is open, stop for the user's answers, per Rules.
5. Write `1-requirements/acceptance-criteria.md`, starting from any criteria the story carries.
6. Size the feature on [../feature-size.md](../feature-size.md), and say which size and why in one line. Small: that line suggests skipping the design and its review, with the reason, and the workflow waits for the user's answer, the stop ../../SKILL.md § Rules allows.
7. Run Review Requirements.
8. Route on the size the review's fixes left. Small, with the user's yes: mark the Design row `skipped` in `index.md`, per [../index-format.md](../index-format.md), and run Build in this session. Simple, or small with a no: go straight on to Write Design in this session. Complex, or a request for the design prompt alone, whatever the size: hand over per Rules, writing `2-design/prompt.md` per [../2-design/prompt-format.md](../2-design/prompt-format.md).

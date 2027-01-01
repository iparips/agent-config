# Project Review

Whether one section of a project is ready for the user to agree to, and for the next section to rest on.

Read by the reviewer that ../review-workflow.md § Review Project starts in a subagent. The section folder it is given says which list below applies, along with Every Section. Read the project's index and the sections before that one first.

## Every Section

- It follows [project-format.md](project-format.md) and, for the index, [project-index-format.md](project-index-format.md), and carries nothing that only one feature needs.
- It agrees with every section before it. Quote both sides of any contradiction.
- Every open decision has options and a recommendation, and none concerns a single feature. An open decision is not a finding here, since the user settles it after this review. One that is hidden in the text is.
- Every claim about code or an outside system still holds. Open each path.
- Every file follows the text-generation skill: its sentence, paragraph and file length, its Formatting section, and its code-mention rules.

## Requirements

- The scope answers the problem in the motivation, and adds nothing the motivation gives no reason for.
- Every feature in the map leaves a working product, and says what the user can do with it. Enabling work is not in the map.
- Every rule and part of the scope belongs to a feature in the map, or to all of them. Name each that no feature builds.
- No rule leaves two readings open.
- Every acceptance check names an observable outcome, and the feature it waits for.

## Architecture

- Every requirement, and every control in the wireframes, has a part responsible for it. Name each that has none.
- Every wireframe shows only what the requirements ask for.
- Data that features share has one owner, and says which feature adds it.
- What is marked built is built. Check it in the repo.
- Every diagram has its own legend for its arrows and for each colour it uses.
- The systems, containers and components diagrams agree: a system or store in one is not missing from the next, and the technologies named are the ones the repo uses.

## Delivery Plan

This review covers the project as a whole, since it is the last.

- The first release gives the whole flow end to end. Walk through it with only those features built, and name the first step that fails.
- Every arrow in the dependency graph points from a work item to one it uses and names what it uses, and none is missing. The legend says so. The key sits directly under the graph, covers every box, and holds no rule, edge case or reason. Look for a feature that uses data, a setting or a screen that a later one adds.
- The table of parallel sessions agrees with the graph. Every enabling item names a feature of the project that needs it. No work item shares a round with one whose code it needs, or whose code it rewrites: check the paths they would touch. An arrow between two in the same round is explained under the table, and what needs both is given to the second to merge.
- Every acceptance check can pass once the feature it waits for is built.
- The index has a row per section and per work item, and links every file.
- Its Outstanding Decisions lists exactly the decisions whose headings say open, and each link lands on one. Search the whole project for `[open`.

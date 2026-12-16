# ADR Workflow

The steps of SKILL.md § Write An ADR. [adr-format.md](adr-format.md) owns what the record looks like.

1. Resolve `<adr_dir>` per the SKILL.md Preflight.
2. List `<adr_dir>`: the highest ADR number among its headings, and any record already dated today, which decides the new file's letter.
3. Gather the evidence the format's sections need: the issue or pull request that raised the decision, the mechanism behind the problem, the measurements that exist, and each option's cost.
4. Write the record per [adr-format.md](adr-format.md), with prose per the text-generation skill and diagrams per the mermaid skill.
5. Render the record with mmdc, per the mermaid skill, where it holds a diagram. Fix every parse error before going on.
6. Check the record against the format file, the text-generation skill's Formatting section and its 120-line limit, which a record stays within.
7. Find the index the repo keeps for its architecture docs: a doc in or above `<adr_dir>` that links the existing records. If there is one, add the record in the shape of its sibling entries. If there is none, say so and add nothing.

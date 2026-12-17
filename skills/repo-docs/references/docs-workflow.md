# Docs Workflow

Steps for the Review and Shape workflows in SKILL.md. [docs-layout-format.md](docs-layout-format.md) owns the target shape; read it first.

## Review

1. List the repo's root docs files, its docs tree and any other folders holding markdown, such as wiki/, doc/ or design/. Read each entry file's headings and each index.
2. Check every slot in the format against what the repo has: present and right, present but misplaced or misshapen, or missing. Skip optional sections the repo has no content for.
3. Check the links: each entry file reaches its audience's pages, each folder has an index listing every page in it, and the same page carries the same one-line description wherever it is listed.
4. Check the numbering, file length and index shape against the text-generation skill's File Structure section.
5. Check docs/spec and the ADRs folder only for location, Skill Inputs rows and inbound links, per SKILL.md's Rules.
6. Report in chat, overview first: one sentence on how close the repo is, then a table with columns Slot, Found, Gap and Proposed fix, worst gap first. Content that fits no slot goes in a short list after the table.

## Shape

1. Run Review, unless one ran in this session and the tree has not changed since.
2. Turn its findings into a numbered plan: each move (old path to new path), each split, each new file with the slot it fills, and each AGENTS.md Skill Inputs row to add. Group by entry file, user docs, developer docs.
3. Present the plan and wait for the user's ok. Apply only the items they agree to.
4. Move files with git mv, so history follows them. Split by the text-generation skill's splitting convention.
5. Write new entry files and indexes from the format. Fill them from content the repo already has; where a section has nothing to say yet, leave the heading out rather than writing a placeholder.
6. Repoint every inbound link, including links from source code, CI workflows and package metadata. Then search the repo for each old path, and fix any that remain.
7. Where docs/spec or ADRs need moving or a Skill Inputs row, hand that item to the sdd or adr skill rather than moving it here.
8. Review every written or edited file against the text-generation skill's Formatting section. Leave the work in the tree and say what is ready to commit.

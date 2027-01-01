# Write Project

The steps of ../../SKILL.md § Write Project. Read first: [project-format.md](project-format.md), [../feature-size.md](../feature-size.md) and [../decisions-file-format.md](../decisions-file-format.md).

## Start A Project

1. Say in one line that the feature is large enough for a project, and which test shows it. Where the user asked for a plain spec, wait for a yes.
2. Create the folder, its section folders and `index.md`, on the project's branch per ../../SKILL.md § Rules.
3. Take the sections in order, each through [its review point](#the-review-points): motivation with requirements, wireframes, architecture, delivery plan.
4. Create a folder per work item, per [project-format.md](project-format.md#work-items), holding its `index.md` alone: a summary, its empty review table, and what is already known that its requirements will need.
5. Report how many streams can start now. Start only the first feature of the first release, with Write Requirements in its folder, unless the user asks for more streams.

## The Review Points

One per section, and the next section is not started until the user agrees to this one. A mistake at the top is copied into every feature after it.

1. Write the section, with its open decisions and their recommendations. Ask before writing only where a blocking decision leaves nothing to write.
2. Run the cold review, per [../review-workflow.md](../review-workflow.md) § Review Project, and fix or reject its findings. Wireframes have none: render each and compare it with the requirements yourself.
3. Then stop for the user, once, with the section already corrected. Name the files to read, the decisions to settle, each finding parked for them, and what they are being asked to agree to:
   - Requirements: the problem, the scope and the split into features
   - Wireframes: the flow and the layout
   - Architecture: the choices that are costly to change later, such as what is kept where
   - Delivery plan: what the first release holds, and what comes after it
4. Apply their answers, and record the day they agreed in the index. Run a second cold review only where the answers changed the section's shape, and say why.

Where a later section shows an agreed one wrong, change it and bring the user that change alone. The section stays agreed otherwise.

## Work On A Work Item

A feature runs Write Requirements, Write Design and Build as a spec of its own. Enabling work starts at Write Design. Both have these additions:

- Each stage reads the project's requirements, architecture and delivery plan before the feature's own files. Its prompts list them first.
- Its requirements link the project's under References § Project, and hold only what this feature adds.
- Before starting, check in the repo that every work item it needs is built, per ../../SKILL.md § Rules.
- When a stage ends, update the work item's row in the project's index. When the build ends, mark it built in the architecture and the delivery plan too.
- A finding that changes a section changes it there. Name every other feature it reaches, and whether that feature's design has to be revised.

## Run Streams Side By Side

1. Give each stream its own checkout, since two sessions in one overwrite each other. Ask the user before making one.
2. Commit a change to a section on its own, and tell the user which other streams have to pick it up.
3. Where two streams come to need the same code, stop the later one and put the overlap in the delivery plan.

## Turn A Spec Into A Project

For a spec that outgrew its folder, or one split into sub-specs. Do it only on the user's yes, with nothing uncommitted in the folder.

1. Propose the feature map and the delivery plan first, and which file moves where.
2. Rename the folder to take `proj-`, keeping its date and letter, and move files with the version control's own move, in a commit that changes nothing but paths and links. Features keep the numbers they had.
3. In a second commit, divide the requirements: what two or more features need goes to the sections, the rest to its feature. Nothing is dropped without saying so.
4. Decisions already made keep their D numbers, wherever they move. New ones in a section take P numbers.
5. Repoint every link, prompts and docs included, and search for the old paths in plain text.
6. Take each section through its review point, in order. What the user settled before stays settled, so bring them only what the split changed or left out.

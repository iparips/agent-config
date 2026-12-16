# Lifecycle Workflows

The steps of ../SKILL.md § Add An Idea and § Archive: the two workflows that start or end a folder's life in the lifecycle stages. Moving a folder is the user's call, so each runs only on their request.

## Add An Idea

1. Draw each section of [idea-format.md](idea-format.md) from the user's words, the conversation, and any source they name, such as interview findings and their synthesis. Read the repo where What or Effort turns on how the code works now.
2. Create the folder in the ideas stage, named per [artifacts-directory.md](artifacts-directory.md), and its `index.md` from the template. Fill every section the evidence supports, and leave out a bullet it cannot support rather than guessing.
3. Implementation Details holds what is known of the approach: the code it touches, prior art, links to related specs. Leave it empty where nothing is known.
4. Where What, Audience or Impact is still empty, ask the user for those sections in one message, then fill them in from the answer.

## Archive

1. Settle the outcome before moving anything. An idea is Won't do, with a reason, or Done, naming the spec that built it. A feature is Shipped, or Dropped with a reason. Where the user gave no reason, ask once.
2. Move the folder into the archive stage under the same name.
3. Update its `index.md` in the same change: an idea's classification, archive line and Status rows per [idea-format.md](idea-format.md), or a feature's state line per [index-format.md](index-format.md). Leave each review row as it stands, and advance `updated`.
4. Repoint every link into the old path, across the repo's docs and its other specs. Search for the old path in plain text too, since a prompt or a design may name it without a link.
5. Report the move, the index lines changed and the links repointed. Leave the result uncommitted.

# Design Prompt Format

The block handed to a fresh agent that will write the design. It is
`0-prompt-design.md` in the spec folder, beside `0-prompt-build.md`, which hands over
the build. Both sort at zero, ahead of the index.

Two prompts because they are two handovers. The design prompt goes out when the
requirements are done and the design is not; the implementation prompt goes out
when the whole spec is done. An agent given the wrong one either designs what is
already designed or builds against decisions nobody made.

The design prompt is spent once the design lands. Keep the file rather than
deleting it: it records what the design phase was asked for, which is what a
reader compares the design against when it went somewhere unexpected.

## Required Structure

A short preamble outside the block, then the pasteable text in a `text` fence,
exactly as [../design/implementation-prompt-format.md](../design/implementation-prompt-format.md)
lays out and for the same reasons.

Inside the fence, in this order:

1. Which spec to design, by folder path, and that this is design only. Say it
   writes no production code and changes nothing under the source tree.
2. Reading order over the spec's own files, and which decisions are settled
   versus open. A settled decision is implemented, not reopened; an open one is
   the agent's to close in the design.
3. The change in a sentence or two, so the agent starts oriented rather than
   inferring it from the requirements.
4. To load this skill and run its Write Design workflow, which also ends the
   stage with its review and the build handover, plus the repo's own conventions
   by file. Name the design-format.md sections that have no content in this
   repo, so the agent drops them rather than inventing content to fill them.
5. The claims about code worth verifying before trusting, with the date they
   were read.
6. The decision with teeth: the open one whose answer shapes the design most,
   and what the design has to say about it either way.
7. What is in scope but secondary, where the spec has such a part.
8. Where to plan the unit tests against, by existing test file.
9. The instruction to report and fix a wrong spec rather than design around it.

## What Only This Prompt Can Say

The same test as the implementation prompt: cut anything the spec already says,
and keep only what no artefact in the folder is the home for.

- Which decisions are the agent's to close, and which are closed. The decisions
  file marks a decision open, but not whose turn it is.
- Which spec claims about code to verify rather than trust, and when they were
  read.
- Which sections of design-format.md do not apply in this repo. No other
  artefact has a home for that fact.
- That a wrong spec is to be fixed, not designed around.

## Design Only

State it in the first sentence and mean it. The commonest failure is an agent
that writes the design and then starts building it, which spends the session's
context on code nobody has reviewed the design for.

Where running the repo's full build has side effects, say which command to use
instead. An agent that reformats the repo while checking its work leaves a diff
the user has to unpick from the design.

## Length

Under 50 lines including the preamble. Longer than the implementation prompt
because the decision walkthrough has no other home, shorter than the spec
because everything else does.

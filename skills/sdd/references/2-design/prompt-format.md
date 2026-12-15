# Design Prompt Format

The block handed to a fresh agent that will write the design. It is
`2-design/prompt.md`, and its sibling `3-build/prompt.md` hands over the build.

## Required Structure

A short preamble outside the block, then the pasteable text in a `text` fence,
exactly as [../3-build/build-prompt-format.md](../3-build/build-prompt-format.md)
lays out.

Inside the fence, in this order:

1. Which spec to design, by folder path, and that this is design only. Say it
   writes no production code and changes nothing under the source tree.
2. Reading order over the spec's own files. Every requirements decision is settled by the handover: the design implements it, and does not reopen it.
3. The change in a sentence or two, so the agent starts oriented rather than
   inferring it from the requirements.
4. To load this skill and run its Write Design workflow, which also ends the
   stage with its review and the build handover, plus the repo's own conventions
   by file. Name the design-format.md sections that have no content in this
   repo, so the agent drops them rather than inventing content to fill them.
5. The claims about code worth verifying before trusting, with the date they
   were read.
6. The decision with teeth: the answer that shapes the design most, and what the design has to do about it.
7. What is in scope but secondary, where the spec has such a part.
8. Where to plan the unit tests against, by existing test file.
9. The instruction to report and fix a wrong spec rather than design around it.

## What Only This Prompt Can Say

The test in [../3-build/build-prompt-format.md](../3-build/build-prompt-format.md) § It Points, It Does Not Restate holds here too. What survives it:

- Which spec claims about code to verify rather than trust, and when they were
  read.
- Which sections of design-format.md do not apply in this repo. No other
  artefact has a home for that fact.
- That a wrong spec is to be fixed, not designed around.

## Design Only

Where running the repo's full build has side effects, say which command to use
instead. An agent that reformats the repo while checking its work leaves a diff
the user has to unpick from the design.

## Length

Under 50 lines including the preamble.

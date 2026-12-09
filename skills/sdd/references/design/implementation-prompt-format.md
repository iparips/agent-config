# Implementation Prompt Format

The block handed to a fresh agent that will build the feature. It is `0-prompt-build.md`
in the spec folder, indexed at zero so it sorts ahead of the index describing
everything else.

A file rather than a section of the index, for two reasons: it gets pasted
whole, so it needs an unambiguous boundary; and the index tells a reader what
the folder holds, where this tells an agent what to do. One file, two audiences,
serves neither.

Write it only once `3-decisions.md` carries no blocking decision. A fresh
session that hits an unmade choice either stops to ask or guesses, and a guess
is the rework the marker exists to prevent. Non-blocking decisions are fine to
hand over: name them in the fence so the agent knows they are deliberate.

## Required Structure

A short preamble outside the block, then the pasteable text in a `text` fence.
The preamble says what the file is for; everything an agent needs sits inside
the fence.

Inside the fence, in this order:

1. What to build, and the folder it is specified in. One sentence.
2. Reading order: which artefacts to read up front, and which to read
   immediately before the commit that needs them.
3. A pointer to the repo's own conventions, by file. Never a copy of them.
4. The claims about code worth verifying before trusting.
5. The end-to-end check the unit suite cannot make, where the feature has one.
6. The instruction to report and fix a wrong spec rather than work around it.
7. The instruction to run the code-review skill's Self-Review once the last commit is green, and report its findings before stopping. The build session may never load this skill, so the prompt is where its stage review is named.

## It Points, It Does Not Restate

The prompt is written last, when the spec is fresh in mind, which is exactly
when restating it feels cheap. It is not: every fact repeated here is a second
place to drift, and the spec is the copy that gets maintained.

Cut anything the spec already says. A trap worth warning about is a trap worth
writing into the design file that owns it, and the reading order already puts
that file in front of the agent before the commit that needs it. Test: if the
line were deleted, would the agent still meet it at the right moment? Then it
belongs in the spec, not the prompt.

The same holds for repo conventions. Name the file that owns them.

## What Only the Prompt Can Say

Five things survive the cut, because no artefact in the folder is their home:

- Reading order, including what to defer until the commit that needs it.
- Which claims about the code to verify rather than trust. A spec written over
  several sessions asserts things about a codebase that may have moved since.
- The end-to-end check that is a judgement rather than an assertion.
- That a wrong spec is to be fixed, not worked around. Without it the agent
  silently builds around the error, and the spec stays wrong for the next
  reader.
- That the build ends with a self-review. The build's stage review lives in
  the code-review skill, which nothing in the folder names.

## Length

Under 40 lines including the preamble. A longer one has started restating the
spec: find the duplicated content and cut it rather than trimming prose.

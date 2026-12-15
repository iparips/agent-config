# Implementation Prompt Format

The block handed to a fresh agent that will build the feature. It is
`3-build/prompt.md` in the spec folder.

A file rather than a section of the index, for two reasons: it gets pasted
whole, so it needs an unambiguous boundary; and the index tells a reader what
the folder holds, where this tells an agent what to do. One file, two audiences,
serves neither.

Write it only once neither decisions file carries a blocking decision. A fresh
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
3. A pointer to the repo's own conventions, by file, and to the code-generation and code-unit-tests skills, loaded before the first commit. Never a copy of them.
4. The claims about code worth verifying before trusting.
5. The end-to-end check the unit suite cannot make, where the feature has one.
6. The instruction to report and fix a wrong spec rather than work around it.
7. The build's last act: once the repo's gate passes, write the Build Notes section of `3-build/review.md` per this skill's review notes format, commit the spec folder alone, and start the review session on `3-build/review-prompt.md`, titled `Build Review - <spec>`. No self-review. The build session may never load this skill, so the prompt is where its handover is named.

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
- That the build ends at a green gate and its notes, then hands over to a review session. Nothing in the folder names that handover.

## Length

Under 40 lines including the preamble. A longer one has started restating the
spec: find the duplicated content and cut it rather than trimming prose.

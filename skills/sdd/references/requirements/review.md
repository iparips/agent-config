# Requirements Review

Whether a spec's requirements are ready for a design session that gets the spec files and nothing else. A handover prompt cannot compensate for a spec that is not ready, so this runs before one is written.

Read by the reviewer the stage review in SKILL.md starts in a subagent.

## Checks

- Every blocking decision in `3-decisions.md` is resolved. An open non-blocking decision is fine and the prompt names it as the design's to close; a blocking one means the design guesses, which is the rework the marker exists to prevent.
- Each scenario carries a concrete Given, When and Then. A scenario that names no observable outcome cannot be designed against or tested.
- In Scope names what changes, not only what the change achieves. A design session should not have to infer which behaviour is in play.
- Out of Scope carries the things a reasonable designer would otherwise pull in. An unstated exclusion gets designed.
- Every code claim in the References section still holds. Open each path and find each class it names: a path or a name that has moved sends the design somewhere that no longer exists.
- Every scenario agrees with what the code does today where it describes today. A scenario promising a line, a message or a state the code never produces is a requirement written against a guess.
- The acceptance criteria are the checks a person runs, not the ones a unit test will cover. The design writes the test plan, so a criteria file holding assertions leaves it nothing to do.

## Verdict

Ready, or not ready with the failing checks. A spec failing only on something the user must settle is reported and parked, not written around.

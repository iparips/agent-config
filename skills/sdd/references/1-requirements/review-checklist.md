# Requirements Review

Whether a spec's requirements are ready for a design written from the spec files and nothing else.

Read by the reviewer the stage review in SKILL.md starts in a subagent.

## Checks

- Every decision in `1-requirements/decisions.md` is resolved, by the user or taken by default. An open one means the design guesses, which is the rework the file exists to prevent. Each is marked `[resolved YYYY-MM-DD]`, never a bare `[resolved]`.
- Each check in `1-requirements/acceptance-criteria.md` carries a concrete Given, When and Then. A check that names no observable outcome cannot be designed against or tested.
- In Scope names what changes, not only what the change achieves. A design session should not have to infer which behaviour is in play.
- Out of Scope, where the file has one, kills a reading someone actually proposed or hands work to a named sibling story, and lists nothing else. A reading the story or the decisions raised and the file leaves standing gets designed.
- Every code claim in the References section still holds. Open each path and find each class it names: a path or a name that has moved sends the design somewhere that no longer exists.
- Every check in the acceptance criteria agrees with what the code does today where it describes today. A check promising a line, a message or a state the code never produces is a requirement written against a guess.
- The acceptance criteria are the checks a person runs, not the ones a unit test will cover. The design writes the test plan, so a criteria file holding assertions leaves it nothing to do.

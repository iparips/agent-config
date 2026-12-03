# Splitting a Class

One controller walked through the five signals in SKILL.md. It was 172 lines and 16 methods when the walk began, and 47 lines holding a queue, a factory, a publisher and a resolver when it ended. The line count was the symptom; the signals found the seams.

## The walk

| Signal                                            | What the old code showed                              | Extracted                          |
| ------------------------------------------------- | ----------------------------------------------------- | ---------------------------------- |
| Methods sharing a parameter                       | Seven of nine private methods took the turn object    | The loop, as the turn runner's run |
| Methods sharing a prefix                          | Five methods named conclude...                        | TurnEndingService and TurnOutcomes |
| A dependency used by one method                   | Two collaborators used almost only inside askModel    | ModelCaller                        |
| Collaborators serving disjoint method sets        | Five collaborators, two jobs, no overlap              | ModelAsker and ToolCallExecutor    |
| Statics beside collaborator-holding methods       | Three static builders next to two instance methods    | TurnOutcomes, all static           |

What stayed was the one method not about running a turn, plus the collaborators every remaining method used.

## Reading the signals

- The parameter list says where behaviour lives. A method that takes the same object as its neighbours is a method of that object's class.
- A shared prefix is a class name the code has not written yet. Drop the prefix once the class carries it: conclude became end on TurnEndingService.
- A collaborator held for one caller widens every other reader's view of the class. Send it with the method.
- After a split by collaborator set, each constructor lists only what its methods use. If both halves still take the same five, the seam was wrong.
- Keeping statics apart from instance methods means a caller never has to know which spelling each method uses.

## What a split is not

- Not a move of lines until each file is under the limit. A class cut at line 120 has two halves that share every collaborator.
- Not a rename. Renames are their own commits; a split that also renames hides which change broke a test.
- Not a chance to tidy the moved body. The body moves byte for byte; see [existing-files.md](existing-files.md).

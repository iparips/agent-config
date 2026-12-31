# Feature Size

## Is It A Project

Size this first. Any one of these makes a feature a project, laid out per [project/project-format.md](project/project-format.md):

- It splits into three or more parts that could each be built, reviewed and used without the next.
- Its requirements would pass the text-generation skill's file limit, or cover screens or systems with no behaviour in common.
- Parts of it could be built side by side.

Each feature of a project is then sized on the scale below. A doubtful project is a project only where the user agrees: its sections cost a stage of their own.

## Small, Simple Or Complex

One scale, read at two thresholds. A package is the unit a repo builds and releases on its own; in a repo of skills, one skill. Any doubt rounds up: a doubtful small is simple, a doubtful simple is complex.

| Test                               | Simple                               | Small                                                              |
|------------------------------------|--------------------------------------|--------------------------------------------------------------------|
| Open decisions                     | None blocking                        | None at all, and the requirements leave no choice of how           |
| Packages the change touches        | One                                  | One                                                                |
| Interfaces that change             | None between packages                | None inside the package either: no new file, type, method or input |
| External API or platform behaviour | Only what the code already exercises | Only what the code already exercises                               |

A feature that fails a Simple test is complex. Every small feature is also simple.

What each size changes:

- Complex: each stage hands over to a fresh session, per ../SKILL.md § Rules.
- Simple: the stages run in one session, all but the build's review.
- Small: as simple, and the design adds nothing a builder needs, since there is no interface to state and no choice to make. Sizing suggests skipping it and its review, never the build's review.

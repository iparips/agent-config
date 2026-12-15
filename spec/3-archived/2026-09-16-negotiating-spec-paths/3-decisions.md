---
created: 2026-09-16
updated: 2026-09-16
---

# Decisions

## Requirements

### Decisions

#### D1: Does an absent sdd.work_categories mean no category layer? [resolved 2026-09-16]

Yes. Ilya: absent means no categories.

It is what collapses two layouts into one rule, so it decides whether the second
layout survives at all.

| Option                                                | Cost                                                         |
|-------------------------------------------------------|--------------------------------------------------------------|
| Absent means no layer, present means one              | A repo wanting one unnamed category has to invent a name     |
| A separate sdd.work_layout naming flat or categorised | Two variables that can disagree, and a third state to define |
| Keep the two layouts and pick on work_dir             | The thing this spec exists to remove                         |

Absence already carries meaning for every other row in the table, so it needs no
new convention. artifacts-directory.md is therefore rewritten as an example of a
categorised tree rather than kept as the definition of the only one.

#### D2: Where do the rows live? [resolved 2026-09-16]

Either level. Ilya: a variable can be set in the user-level AGENTS.md or the
repo-level one, and the repo level wins.

A user working mostly in one shape sets it once at user level; a repo that
disagrees says so and is believed, since it is the thing being described. The
existing preflight already reads both tables but never says which wins, so this
settles a question the mechanism left open rather than adding one.

Neither tree carries a Skill Inputs table today: this repo has an
AGENTS.global.md without one, obsidian-tyto a docs/AGENTS.md without one. The
defaults mean both behave as they do now, so the skill change lands first and
each tree opts in when it wants to.

#### D3: Does the skill write a missing table, or ask? [resolved 2026-09-16]

Neither. Ilya: a missing layout row uses its default, and only a missing required
variable still asks.

This is the table's existing shape rather than a new rule: every row already
declares its own absent-row behaviour, and the two layout rows declare a default
where `<work_dir>` declares a stop. A missing layout row costs only today's
behaviour; a missing work directory has no safe guess, which D4 covers.

#### D4: Is the work directory a path inside the repo? [resolved 2026-09-16]

Yes. Ilya: work_dir should be configured per repo, a path related to that repo
rather than a random one.

The draft added sdd.spec_root because `<work_dir>` was absolute and named a tree
outside the checkout, so a repo had no variable for its own spec folder. Two
names for one concept is what D1 rejected elsewhere, and the redundancy was the
symptom rather than the problem.

| Option                                     | Cost                                                    |
|--------------------------------------------|---------------------------------------------------------|
| work_dir relative to the repo              | Chosen                                                  |
| A second row for a repo's spec root        | Two names for one concept, and the two-tree split stays |
| work_dir absolute, relative when it is not | One variable meaning two things, resolved two ways      |

The notes vault stops being a kind of tree and becomes a repo like any other,
setting its own work directory and its own categories. That is what leaves one
tree shape with optional levels rather than a repo shape and a vault shape, and
it is most of why the second layout can go.

It stays mandatory. Ilya: a repo that has not specified one is asked. A default
would quietly create a second spec tree beside the one a repo already keeps
elsewhere, and a wrong folder committed costs more than a question. The draft
had it defaulting, which was wrong for the same reason the old absolute path
was: guessing where work belongs.

### Assumptions

- The Skill Inputs mechanism is the right home rather than a new config file.
  It already resolves three variables, states the absent-row behaviour for each,
  and manage-skill names it as the way to avoid hardcoding a path. If a layout
  turns out to need structure a table row cannot carry, such as per-stage
  categories, the mechanism is wrong and a config file is the fallback.
- Both projects genuinely share the stage rule, so the skill can own it. Each
  states it in its own words today, which is the duplication that makes it a
  rule rather than a convention. If a third project numbers on the way in, the
  rule becomes a fourth variable instead.

## Design

Written when the design is.

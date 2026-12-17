---
name: pause-work
description: >
  Record where a piece of work stopped, as a Next note under the project's heading in a notes
  file the user keeps, then stop. Load when the user says "pause work", "wrap up" or
  "I'm stopping", in any repo.
---

# Pause Work

Leaves a short note saying where a project stopped and what comes next, in a file outside the repo, so the thread can be picked up later from anywhere.

## Glossary

- Notes file - the file the note is written in, from `pause_work.notes_file`.
- Project heading - the line in the notes file that names a project, in whatever style the file uses. The current project is what the session has been working on; in a code repo, match the repo to the heading the file already uses for it, which may be a shorter name.

## Preflight: Resolve Skill Inputs

Resolve each input per the Skill Inputs section of the user-level AGENTS.md, which owns the lookup, the defaults and the ask for a required input.

| Variable                    | Holds                                                                                  | Read by    | Required | Default                                                                   |
|-----------------------------|----------------------------------------------------------------------------------------|------------|----------|---------------------------------------------------------------------------|
| pause_work.notes_file       | the notes file's path; `{week}` in it stands for today's ISO week number, zero-padded | Pause Work | yes      | -                                                                         |
| pause_work.placement_rules  | a doc saying where in the notes file the note goes, and how a new heading is added     | Pause Work | no       | directly under the project heading; a new heading copies the others' style |

## Workflows

### Pause Work

Triggers: "pause work", "wrap up", "I'm stopping".

1. Do not finish code, run tests or commit first.
2. Open the notes file. If it does not exist, ask before creating it, and stop until answered.
3. Read `pause_work.placement_rules` where one is set. Find the project heading, adding one if there is none, and write the note where those rules say. Where the project already has a Next note, overwrite it in place.
4. Show the user the note, say "Thread is held.", then stop. Do not suggest more work.

## Next Note Format

```markdown
Next note
- Aiming for: <the goal, and why it matters to me>
- Stopped at: <where we got to>
- Next: <one concrete step>
- Watch out: <anything that would trip me up>
```

- Leave out the Watch out line when nothing applies.
- Where the working tree has uncommitted changes, say so in Stopped at, naming the repo.
- Write it in the user's terms: what the work is for, not the code's internals.

## Rules

- Change nothing else in the notes file: no other heading, item or blank line.

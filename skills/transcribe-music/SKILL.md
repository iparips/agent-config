---
name: transcribe-music
description: >
  Convert a song written with letter chords into a baritone ukulele song note: a stave of every chord's notes and degrees, then the lyrics with chords above them. Load when the user says "transcribe this song", "transcribe music", "convert this song to bari notation", "write the sheet music for this song", "write the fingering chart for this song", or pastes or points at a song with letter chords and asks for it in the bari song format.
---

# Transcribe Music

Turns a chord sheet (lyrics plus chord letters) into a song note under the bari ukulele folder. The note shape lives in [references/song-template.md](references/song-template.md).

## Dependencies

Composed with these, each loaded where a step names it. The skill restates none of their rules.

- text-generation - the song note.

## Glossary

- Bari chords note - `<bari_root>/chords.md`. Owns every chord shape, the stave conventions, and the degree legend.
- Song note - one file per song under `<bari_root>/songs/`, named for the song in lowercase hyphenated form.

## Preflight: Resolve bari_root

Resolve it per the Skill Inputs section of the user-level AGENTS.md, which owns the lookup and the ask for a required input.

| Variable  | Holds                                                | Read by        | Required | Default |
|-----------|------------------------------------------------------|----------------|----------|---------|
| bari_root | the folder holding your baritone ukulele chords note | every workflow | yes      | -       |

The value is relative to the repo root. A row naming a folder that does not exist is treated as missing.

## Workflows

### Transcribe a Song

Triggers: "transcribe this song", "transcribe music", "convert this song to bari notation", "write the sheet music for this song", "write the fingering chart for this song".

1. Read the template and the Bari chords note.
2. List the chords in the order they first appear. For each, take its shape from the Bari chords note.
3. A chord missing from that note: derive the shape from its tenor mapping table, write it into the stave, and offer to add it to the Bari chords note.
4. Write the song note per the template. When the song note already exists, replace its content and keep the lyrics as the user wrote them.

## Rules

- Never duplicate on the page. The song block renders a diagram for each chord it uses, so add no separate diagram block. Do not copy content from the Bari chords note, such as the open-strings stave: link to it.
- Never invent lyrics or chords. A gap or an unclear chord placement is a question for the user.
- Load the text-generation skill before writing the note.

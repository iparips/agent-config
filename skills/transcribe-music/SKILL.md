---
name: transcribe-music
description: >
  Convert a song written with letter chords into a baritone ukulele song note: a stave of every chord's notes and degrees, then the lyrics with chords above them. Load when the user says "transcribe this song", "transcribe music", "convert this song to bari notation", "write the sheet music for this song", "write the fingering chart for this song", or pastes or points at a song with letter chords and asks for it in the bari song format.
---

# Transcribe Music

Turns a chord sheet (lyrics plus chord letters) into a song note under the bari ukulele folder. The note shape lives in [references/song-template.md](references/song-template.md).

## Glossary

- Bari chords note - `<bari_root>/chords.md`. Owns every chord shape, the stave conventions, and the degree legend.
- Song note - one file per song under `<bari_root>/songs/`, named for the song in lowercase hyphenated form.

## Preflight: Resolve bari_root

Read the `## Skills Variables` or `## Skill Inputs` table in the repo's CLAUDE.md or AGENTS.md. Take the row whose Skill column is `transcribe-music` and whose Variable is `bari_root`. The value is relative to the repo root.

If the row is missing or the folder does not exist, STOP and ask:

> "I need the folder holding your baritone ukulele chords note. Please add a `transcribe-music` / `bari_root` row to the Skills Variables table in CLAUDE.md, or tell me the folder now and I'll add it."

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

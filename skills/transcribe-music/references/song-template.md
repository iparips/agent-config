# Song Note Template

Fill the placeholders in angle brackets. The note has no h1: the filename is the title.

````markdown
## Bari chords

Shapes from [[<bari_root>/chords|Bari chords]]. Staves follow its conventions and [[<bari_root>/chords#Degree legend|degree legend]].

```abc
X:1
L:1/4
K:C
"<Chord 1>"<n1> <n2> <n3> <n4> | "<Chord 2>"<n1> <n2> <n3> <n4> |]
w: <note names, low string to high, all chords in one row>
w: <degrees, one per note, all chords in one row>
```

## Song

```chords-ukulele-baritone
<Section label:>
<chord line>
<lyric line>
```
````

## Stave

- One bar per chord, in the order each chord first appears in the song.
- Four notes per bar, one per string, low to high: D G B E.
- Take the fret numbers from the chord's shape in the Bari chords note.
- Write each note an octave above sounding pitch. Open strings anchor the octave: D string `D`, G string `G`, B string `B`, E string `e`. Count up the frets from there, so the B string's first fret is `c`.
- Accidentals use `^` for sharp and `_` for flat. Spell them the way the Bari chords note spells that chord.
- The second `w:` row names each note's degree, using the Bari chords degree legend.

## Song block

- Each chord sits on its own line, directly above the first letter of the syllable where it changes.
- Keep the lyrics and their spelling exactly as given.
- Keep section labels such as `Verse:` or `Chorus:`. Drop labels that only number the lines.
- Convert inline notation such as `[Am]lyric` to the chord-over-lyric layout.
- An instrumental passage goes on one line, as `Interlude: | G  D | C |`.

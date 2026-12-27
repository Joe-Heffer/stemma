---
title: Sheet music
---

# Sheet music

`stemma score` reads each part's MIDI file (generated or hand-written),
quantises it to `score.grid` and writes notation with
[music21](https://web.mit.edu/music21/): bars, rests, ties over barlines,
chords where notes overlap, pitches spelt for the key, a rehearsal mark per
section and a dynamic per section from the mean velocity. Drums go on a
percussion stave using the GM drum map.

* `renders/score/<slug>.musicxml` opens in MuseScore, Dorico, Sibelius,
  Finale and Verovio.
* `renders/score/<slug>.ly` is LilyPond source. With `lilypond` installed it
  is compiled to `<slug>.pdf`; without it the PDF is skipped with a warning.

```yaml
score:
  grid: 16                         # 4, 8, 16, 32; 12 or 24 allow triplets
  formats: [musicxml, ly, pdf]
parts:
  - name: bass
    score: {clef: bass_8}          # auto, treble, treble_8, bass, bass_8, alto, percussion
  - name: fx
    score: {include: false}        # leave a part off the score
```

Each part also takes `octave_shift` (transpose the written part) and `name`
(the staff label). The report lists, per part, the stave, bar count, notes,
chords, rests, written range and how far quantising moved notes. `off_grid`
counts notes more than a quarter of a grid step away from the grid, which
usually means the part needs a finer or triplet grid.

The score is a reading of the MIDI, not an engraving: humanised timing is
snapped to the grid and note lengths are rounded. In flat keys every
accidental is spelt as a flat and in sharp keys as a sharp.

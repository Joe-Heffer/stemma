# Late Tape

## Brief

A short lo-fi hip hop loop for streaming (−14 LUFS), about 46 seconds. Mood:
late-night, warm, a little hazy and unhurried. References in words: dusty
boom-bap drums with lazy swung hats, a round sine bass, soft electric-piano
seventh chords and a sparse, mellow synth melody. 84 bpm, F major, 4/4. No hard
constraints; it should loop.

## Decisions

* Form: intro 4 bars (keys alone, then kick and hats; bass from bar 3), main 8
  (full band and lead, fill in the last bar), outro 4 (lead out, kick and rim,
  cadence to a held Fmaj9). 16 bars = 45.7 s.
* Harmony: Gm9 – C9 – Fmaj9 – Dm9, one chord per bar (ii–V–I–vi). The outro
  replaces the last two bars with Gm9/C9 – Fmaj9 so it ends on the tonic.
* Feel: every off-beat eighth is swung to the third triplet (2/3 of a beat),
  so `score.grid` is 24.
* Registers: bass F1–A2 (sine with a little drive), keys E3–G4 in rootless
  voicings (`pluck` on a triangle wave with sustain, two detuned voices),
  lead A4–G5 (`pulse-lead` with cutoff lowered to 1200 Hz). Kick tuned to C2
  (65.4 Hz), the fifth.
* Builtin synth only, so the track builds without FluidSynth or soundfonts.
* Mix kept plain for the sketch: faders, highpasses on keys and lead, one
  reverb send bus.

## Ideas for next revisions

* Low end is heavy (master `low` −1.8 dB, centroid 282 Hz) and kick and bass
  mask at 63 Hz: shorten `kick_decay` or sidechain the bass from the drums.
* Lo-fi colour: a gentle highshelf cut or lowpass on the mix, tape-style drive.
* A pad or vinyl-noise texture for the intro and outro.

## Revision log

| Rev | Change | Why (analysis or listening note) |
|-----|--------|----------------------------------|
| 1   | First sketch: swung boom-bap kit, sine bass, EP-style keys on ii–V–I–vi, pentatonic lead in the main section | First build. Master −14.0 LUFS, −1.04 dBTP, crest 14.5 dB, PLR 13.0 dB, LRA 5.8 LU; limiter max 1.6 dB, mean 0.03 dB. Tempo 84.0, `key_tonal` D minor (relative of F). Sections −17.8 / −13.2 / −15.8 LUFS. Masking drums/bass at 63 Hz (0.4 dB apart), expected, left for a mix revision. Keys `off_grid` 43 notes is the strum. |

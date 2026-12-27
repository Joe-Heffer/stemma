---
title: Tracks and the spec
---

# Tracks and the spec

`track.yaml` holds title, tempo, key, time signature, ordered sections with bar
counts, parts (role, source, generator or MIDI file, sound reference, mix
settings), buses, the stereo mix bus, mastering targets (default −14 LUFS
integrated, −1 dBTP) and optional analysis target ranges. See
[`tracks/example-sketch/track.yaml`](https://github.com/Joe-Heffer/stemma/blob/main/tracks/example-sketch/track.yaml) and the schema for every field.

### Sources

* `builtin`: numpy synth presets `sine`, `saw-bass`, `pulse-lead`, `soft-pad`,
  `pluck`, and a synthesised GM drum `kit`. Override any parameter with
  `sound.params`.
* `fluidsynth`: `sound.soundfont` (manifest name or path), `program`, `bank`.
  Rendered dry (FluidSynth reverb and chorus off) so the mix stage owns effects.
* `sfizz`: `sound.path` to an `.sfz` file.
* `csound`: `sound.path` to an orchestra (`.orc`) with no header. stemma adds
  `sr`, `ksmps`, `nchnls = 2`, `0dbfs = 1`, and writes one score event per
  note with p4 = Hz, p5 = amplitude 0–1, p6 = MIDI note, p7 = velocity.
* `faust`: `sound.path` to a `.dsp` with `freq`, `gain` and `gate` controls.
  stemma compiles it with an offline note-player architecture and caches the binary.

### Mixing and mastering

[The mixing reference](mixing.md) is the full reference: signal flow, every
effect and its parameters, sidechain, automation, the mastering chain, plots
and how to read the analysis.

* Effects: `gain`, `highpass`, `lowpass`, `peak`, `lowshelf`, `highshelf`,
  `compressor`, `limiter`, `gate`, `transient`, `reverb`, `delay` (in `beats`
  or `seconds`), `distortion`, `chorus`, `stereo_width` (with
  `mono_below_hz`), `mid_side_eq` and `convolution` (impulse responses), on
  parts, buses, the mix bus or the master. With Pedalboard installed
  (`mix.engine: auto`) the classic effects run through Pedalboard; otherwise,
  and for the stereo, gate, transient and convolution effects, through
  stemma’s numpy/scipy code. The engine used is recorded in
  `renders/mix.json`; pin it with `mix.engine` when you need renders to match
  across machines. Every compressor, limiter and gate reports its gain
  reduction there.
* `parts[].mix.sidechain` ducks a part under another part’s stem (bass under
  the kick).
* `automation` sets a part’s or bus’s level, or mutes it, per section, with
  optional ramps.
* `master.fx` is a mastering chain before loudness normalisation;
  `master.limiter` sets the limiter’s release and look-ahead, and
  `master.json` reports how hard it worked.

## Repository layout

```
CLAUDE.md                 instructions for agents working in this repo
.claude/skills/           agent skills: new track, write a part, mix revision, master, …
docs/                     the documentation site (GitHub Pages), including mixing.md
src/stemma/               the package and CLI
  schema/track.schema.json  JSON Schema for track.yaml
  render/                 builtin synth, FluidSynth, sfizz, Csound and Faust backends
  templates/track/        what `stemma new` copies
sounds/                   shared patches and the soundfont manifest, with licences
tracks/<slug>/
  track.yaml              the spec
  parts/*.py              part generators (build(ctx) → notes)
  midi/                   one MIDI file per part (generated or hand-written)
  patches/                Faust, Csound or SFZ sources made for this track
  notes.md                brief, decisions, revision log
  renders/                build output, gitignored
tests/
```

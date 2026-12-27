---
title: Sound sources
---

# Sound sources

Each part names its `source`. External renderers are detected at run time; `stemma doctor` lists what is available. Audio from ElevenLabs is covered in [ElevenLabs audio](elevenlabs.md).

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

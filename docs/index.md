---
title: Stemma
---

# Stemma

Command-line tooling that lets an AI agent such as Claude Code produce music
tracks and sounds from a written brief, with no DAW and no GUI.

* Everything runs headlessly and reproducibly: `make all TRACK=<slug>`.
* Text is the source of truth. A track is a YAML spec, Python part generators,
  MIDI and patch sources. Rendered audio is a gitignored build artefact.
* Open formats throughout: YAML validated by JSON Schema, Standard MIDI Files,
  SF2/SF3, SFZ, Csound and Faust source, WAV and FLAC, and sheet music as
  MusicXML and LilyPond.
* `stemma analyse` turns audio into JSON (loudness, loudness range, true
  peak, spectral balance, tempo, key, stereo width, clipping, limiter gain
  reduction, per-section figures and what changed since the last run) so an
  agent can “hear” its work and iterate. `stemma plot` draws spectra, a
  spectrogram and loudness over time as PNGs it can look at.

## Start here

* [Getting started](getting-started.md): install the tools and build the example track.
* [Tracks and the spec](tracks.md): the files that make up a track.
* [Commands](commands.md): the `stemma` CLI.
* [Working with agents](agents.md): the loop an agent follows, and the skills.

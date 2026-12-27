---
title: Commands
---

# Commands

All commands take a track slug (a folder under `tracks/`) and print JSON on stdout.

| Command | What it does |
|---------|--------------|
| `stemma new <slug> [--title T]` | Scaffold a track from the template |
| `stemma validate <slug>` | Validate `track.yaml` and print the bar/section map |
| `stemma midi <slug> [--part P]` | Run part generators, write `midi/<part>.mid`, report note ranges |
| `stemma render <slug> [--part P] [--section S] [--force] [--force-generate]` | Render stems; unchanged parts come from the cache |
| `stemma mix <slug> [--section S]` | Per-part fx, sidechain, gain, automation, pan, buses and sends into `renders/mix.wav` |
| `stemma master <slug> [--section S]` | Mastering chain, loudness normalisation and true-peak limiting to WAV, FLAC, MP3 or Ogg |
| `stemma analyse <slug> [--section S] [--stem P]` | Measurements per stem, mix, master and section, the change since the last run, and warnings |
| `stemma plot <slug> [--section S] [--kind K …] [--stem P …]` | Stem spectra, spectrogram and loudness over time as PNG in `renders/plots/` |
| `stemma analyse --file X.wav` | Analyse any audio file |
| `stemma score <slug> [--part P] [--section S] [--format …]` | Sheet music in `renders/score/`: MusicXML, LilyPond and PDF |
| `stemma reference <slug> [--prompt T] [--seconds N] [--file X]` | Generate a reference track from the brief (ElevenLabs) or load one, and compare the master with it |
| `stemma all <slug> [--section S]` | The whole chain |
| `stemma doctor` | Which external tools, soundfonts and engines are available |
| `stemma sounds list` / `fetch [NAME]` | Shared sounds from `sounds/manifest.yaml` |

`--section` renders, mixes and masters just one section into
`renders/sections/<name>/`, which keeps iteration fast.

The Makefile wraps these: `make render TRACK=example-sketch ARGS="--part lead"`.

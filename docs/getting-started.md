---
title: Getting started
---

# Getting started

## Prerequisites

Required:

* [uv](https://docs.astral.sh/uv/) (it installs Python 3.12+ and every Python dependency)
* GNU Make

Optional external renderers, each detected at run time (`stemma doctor`):

| Tool | Used for | Debian/Ubuntu |
|------|----------|---------------|
| FluidSynth + a GM soundfont | `source: fluidsynth` (SF2/SF3) | `sudo apt install fluidsynth fluid-soundfont-gm` |
| sfizz (`sfizz_render`) | `source: sfizz` (SFZ) | build from [sfizz](https://sfz.tools/sfizz/) or use its OBS packages |
| Csound | `source: csound` | `sudo apt install csound` |
| Faust + a C++ compiler | `source: faust` | `sudo apt install faust g++` |
| Pedalboard | higher-quality mix effects | `uv sync --extra fx` |
| matplotlib | PNG plots from `stemma plot` (music21 usually installs it) | `uv sync --extra plot` |
| LilyPond | PDF sheet music from `stemma score` | `sudo apt install lilypond` |

SoX and ffmpeg are handy for inspecting renders but not required.

The example track uses the built-in synthesiser for drums, bass and lead, so
`make all TRACK=example-sketch` works from a clean clone with only uv and make.
Its pad part uses FluidSynth and is marked `optional`, so it is skipped with a
warning when FluidSynth is missing.

## Quick start

```sh
git clone https://github.com/joe-heffer/stemma && cd stemma
make all TRACK=example-sketch          # midi → render → mix → master → analyse
ls tracks/example-sketch/renders       # stems/, post-mix/, mix.wav, master.wav, master.flac, analysis.json
make test
```

Start a new track:

```sh
uv run stemma new night-drive --title "Night Drive"
$EDITOR tracks/night-drive/track.yaml tracks/night-drive/parts/*.py
uv run stemma all night-drive
```

# Audio AI tools and models

Alternatives considered for work around stemma: splitting recordings into
stems, transcribing audio to MIDI and generating music. None is a dependency
of the project.

Checked on 27 December 2026 against project pages and model cards. Licences
and requirements change, so check again before relying on a row. “Not stated”
means the pages read did not say.

The reference machine has 12 CPU threads, 15 GB of RAM and an AMD Radeon
RX 580. ROCm no longer supports that card, so assume CPU only.

## Stem separation

| Tool | What it does | Licence | CPU and hardware |
|------|--------------|---------|------------------|
| [Demucs v4.1](https://github.com/adefossez/demucs) (Meta origin) | 4 stems; 6 with the experimental `htdemucs_6s` | Code MIT. **Weights unclear**, according to the author | Runs on CPU, about 1.5× track length |
| [DeFormer](https://github.com/facebookresearch/DeFormer) (Meta) | 12 stems | Code and weights CC BY-NC 4.0; gated | CPU not stated |
| [SAM Audio](https://github.com/facebookresearch/sam-audio) (Meta, December 2025) | Isolates a sound described in text or marked by time span | SAM License (no non-commercial clause seen); gated | CUDA GPU recommended; CPU speed not stated |
| [python-audio-separator](https://github.com/nomadkaraoke/python-audio-separator) | Runner for UVR models, including BS-RoFormer | Code MIT. Weights licences not stated | CPU supported |

## Audio to MIDI

| Tool | What it does | Licence | CPU and hardware |
|------|--------------|---------|------------------|
| [MuScriptor](https://github.com/muscriptor/muscriptor) (Kyutai and Mirelo) | Multi-instrument transcription | Code MIT. **Weights CC BY-NC 4.0**; gated | `small` model suggested for CPU |
| [Basic Pitch](https://github.com/spotify/basic-pitch) (Spotify) | Simpler transcription | Apache 2.0 | Lists Python up to 3.11 only (stemma needs 3.12+) |

## Generation

| Tool | What it does | Licence | CPU and hardware |
|------|--------------|---------|------------------|
| [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) | Songs and stems; `extract` and `lego` modes in `base` and `xl-base` only | MIT | CPU supported; speed not stated |
| [Magenta RealTime 3](https://magenta.withgoogle.com/magenta-realtime-3) (Google, December 2026) | Live accompaniment | Code Apache 2.0, weights CC BY 4.0 | Apple Silicon for real time; NVIDIA GPU offline |

stemma already uses the ElevenLabs Music API for generated parts; see the
README.

## Agent skills

[googlecreativelab/agent-skills](https://github.com/googlecreativelab/agent-skills)
(Apache 2.0, not an officially supported Google product) is mostly skills for
browser music apps. The idea worth borrowing is chord detection on reference
audio. It points to Essentia, which is AGPL-3.0, so try `librosa` first.

## Using these with stemma

* Do not put audio or MIDI produced by non-commercial or unclear models into a
  track meant for commercial release without checking the terms.
* Separating a recording gives no rights to release any part of it.
* Ask before adding any of these as a Python dependency.

## Running Demucs outside the project

```sh
uvx --python 3.12 --torch-backend cpu --with numpy demucs -d cpu -n htdemucs -o OUT_DIR "song.wav"
```

Stems are written to `OUT_DIR/htdemucs/<file name>/`. Demucs 4.1.0 needs the
`--with numpy`. On the reference machine a 5 min 19 s file took about 3.5
minutes, including start-up.

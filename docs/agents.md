---
title: Working with agents
---

# Working with agents

`CLAUDE.md` at the root of the repository holds the instructions an agent follows.

## The loop

1. **Brief.** Write the purpose, mood, length, references and constraints in the track’s `notes.md`.
2. **Spec.** Set tempo, key, metre and sections in `track.yaml`, then run `stemma validate <slug>`.
3. **Parts.** Write one generator per part and check it with `stemma midi <slug> --part P`.
4. **Render** what changed with `stemma render <slug> --part P --section S`.
5. **Analyse** with `stemma analyse <slug>` and read the figures and warnings.
6. **Revise** one thing at a time, and check the report’s `delta`.
7. **Commit** each working revision and add a row to the revision log.

The [mixing reference](mixing.md) covers what happens between stems and the master.

## Skills

`.claude/skills/` holds skills that Claude Code loads on demand: starting a
track from a brief, writing part generators, one analysis-driven mix
revision, mastering, recording a revision, generated (ElevenLabs) parts and
adding licensed sounds. Each is a step-by-step procedure with the exact
commands and the figures to read. `CLAUDE.md` lists them; `tests/test_skills.py`
keeps their commands in step with the CLI.

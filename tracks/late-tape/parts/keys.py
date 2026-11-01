"""Soft electric-piano chords in rootless voicings, E3 to G4.

Gm9 (F A Bb D) – C9 (E G Bb D) – Fmaj9 (E G A C) – Dm9 (F A C E): each moves by
a step or holds common tones. Even bars hit beat 1 and a soft stab on the swung
"and" of 3; odd bars hit beat 1 and anticipate the next chord on the swung
"and" of 4, which then rings over the barline. The intro's first two bars are
held chords; the outro cadences Gm9/C9 – Fmaj9 and holds the last chord.
"""

SWING = 2 / 3
VOICINGS = {
    "Gm9": ["F3", "A3", "Bb3", "D4"],
    "C9": ["E3", "G3", "Bb3", "D4"],
    "Fmaj9": ["E3", "G3", "A3", "C4"],
    "Dm9": ["F3", "A3", "C4", "E4"],
}
FINAL = ["E3", "A3", "C4", "G4"]  # Fmaj9 with the ninth on top
PROGRESSION = ["Gm9", "C9", "Fmaj9", "Dm9"]


def chords_in(ctx, bar):
    n = int(bar // ctx.beats_per_bar)
    if n == ctx.total_bars - 2:
        return [(0, "Gm9"), (2, "C9")]
    if n == ctx.total_bars - 1:
        return [(0, "Fmaj9")]
    return [(0, PROGRESSION[n % 4])]


def build(ctx):
    bars = ctx.bars()
    anticipated = False
    for k, bar in enumerate(bars):
        section = ctx.section_at(bar).name
        i = ctx.bar_in_section(bar)
        chords = chords_in(ctx, bar)
        name = chords[0][1]

        if k == len(bars) - 1:
            ctx.chord(FINAL, bar, 4, 78, strum=0.08)
            continue
        if len(chords) == 2:
            ctx.chord(VOICINGS["Gm9"], bar, 2, 76, strum=0.03)
            ctx.chord(VOICINGS["C9"], bar + 2, 2, 72, strum=0.03)
            continue
        if section == "intro" and i < 2:
            ctx.chord(VOICINGS[name], bar, 3.8, 66, strum=0.05)
            continue

        if not anticipated:
            ctx.chord(VOICINGS[name], bar, 2.5 if k % 2 == 0 else 3.5, 80, strum=0.03)
        anticipated = False

        if k % 2 == 0:
            ctx.chord(VOICINGS[name], bar + 2 + SWING, 0.6, 58, strum=0.02)
        elif len(chords_in(ctx, bars[k + 1])) == 1 and k + 1 < len(bars) - 1:
            nxt = chords_in(ctx, bars[k + 1])[0][1]
            ctx.chord(VOICINGS[nxt], bar + 3 + SWING, 2.5, 76, strum=0.03)
            anticipated = True

    ctx.humanise(timing=0.008, velocity=5)

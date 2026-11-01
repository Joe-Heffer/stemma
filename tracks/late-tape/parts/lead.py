"""Sparse pulse melody in F major pentatonic (plus the E of Fmaj9), A4 to G5.

Main section only: two four-bar cycles over Gm9 – C9 – Fmaj9 – Dm9. Bars 1–2
call, bars 3–4 answer and settle on A4; the second cycle repeats the call with
a varied end and climbs to G5 over Fmaj9 before falling back to A4. Chord tones
on strong beats; off-beats are triplet-swung like the kit.
"""

S = 2 / 3
# (beat, pitch, length, velocity) per bar of the main section.
PHRASES = [
    [(S, "D5", 0.33, 76), (1, "F5", 1, 92), (2 + S, "D5", 0.33, 72), (3, "C5", 1, 84)],
    [(0, "D5", 1.5, 88), (2, "C5", S, 76), (2 + S, "A4", 1.33, 80)],
    [(S, "A4", 0.33, 72), (1, "C5", S, 84), (1 + S, "D5", 0.33, 72), (2, "E5", 1.5, 90)],
    [(0, "D5", S, 80), (S, "C5", 0.33, 70), (1, "A4", 2.5, 82)],
    [(S, "D5", 0.33, 78), (1, "F5", 1, 94), (2 + S, "D5", 0.33, 74), (3, "D5", 1, 86)],
    [(0, "E5", 1, 88), (1 + S, "D5", 0.33, 74), (2, "C5", 1.5, 84)],
    [(S, "C5", 0.33, 76), (1, "F5", 1, 96), (2, "G5", S, 100), (2 + S, "E5", 1.33, 88)],
    [(0, "D5", S, 82), (S, "C5", 0.33, 72), (1, "A4", 2.5, 80)],
]


def build(ctx):
    for bar in ctx.bars("main"):
        for beat, pitch, length, vel in PHRASES[ctx.bar_in_section(bar) % len(PHRASES)]:
            ctx.add(pitch, bar + beat, length, vel)
    ctx.humanise(timing=0.01, velocity=6)

"""Round sine bass locked to the kick, F1 to A2.

Progression, one chord per bar: Gm9 – C9 – Fmaj9 – Dm9 (ii–V–I–vi in F); the
outro's last two bars cadence Gm9/C9 – Fmaj9. Roots on beat 1 and the swung
"and" of 3 with the kick, the fifth on the pickup kick in alternate bars, and a
chromatic approach on the swung "and" of 4 into the next root. Enters in bar 3
of the intro; the last bar holds F1.
"""

SWING = 2 / 3
ROOTS = {"Gm9": 31, "C9": 36, "Fmaj9": 29, "Dm9": 38}  # G1 C2 F1 D2
PROGRESSION = ["Gm9", "C9", "Fmaj9", "Dm9"]


def chords_in(ctx, bar):
    """(offset, chord) pairs for the bar starting at beat `bar`."""
    n = int(bar // ctx.beats_per_bar)
    if n == ctx.total_bars - 2:
        return [(0, "Gm9"), (2, "C9")]
    if n == ctx.total_bars - 1:
        return [(0, "Fmaj9")]
    return [(0, PROGRESSION[n % 4])]


def build(ctx):
    bars = ctx.bars()
    for k, bar in enumerate(bars):
        section = ctx.section_at(bar).name
        i = ctx.bar_in_section(bar)
        if section == "intro" and i < 2:
            continue
        chords = chords_in(ctx, bar)

        if k == len(bars) - 1:
            ctx.add(ROOTS["Fmaj9"], bar, 4, 100)
            continue
        if len(chords) == 2:  # Gm9 then C9, half a bar each
            ctx.add(ROOTS["Gm9"], bar, 1.5, 98)
            ctx.add(ROOTS["C9"], bar + 2, 1.5, 92)
            continue

        root = ROOTS[chords[0][1]]
        ctx.add(root, bar, 0.9, 104)
        if section == "main" and i % 2 == 1:
            ctx.add(root + 7, bar + 1 + SWING, 0.3, 80)
        ctx.add(root, bar + 2 + SWING, 0.6, 92)

        next_root = ROOTS[chords_in(ctx, bars[k + 1])[0][1]]
        if section == "main" and next_root != root:
            approach = next_root - 1 if next_root > root else next_root + 1
            ctx.add(approach, bar + 3 + SWING, 0.3, 74)

    ctx.humanise(timing=0.004, velocity=3)

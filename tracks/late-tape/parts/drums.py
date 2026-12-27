"""Boom-bap kit with triplet-swung hats, ghost snares and a fill into the outro.

Kick on 1 and the swung "and" of 3, with a pickup on the swung "and" of 2 in
alternate bars; snare on 2 and 4; closed hats on swung eighths with an open hat
on the last off-beat of every other bar. Intro: silent for two bars, then kick
and hats. Outro: kick and rim, hats for two bars, a single kick to finish.

GM numbers: 36 kick, 37 rim, 38 snare, 42 closed hat, 46 open hat, 49 crash,
45 and 48 toms.
"""

KICK, RIM, SNARE, HAT, OPEN_HAT, CRASH, TOM_LO, TOM_HI = 36, 37, 38, 42, 46, 49, 45, 48
SWING = 2 / 3  # off-beat eighths land on the third triplet


def eighths():
    """Swung eighth positions in one bar, with a flag for the off-beats."""
    for beat in range(4):
        yield beat, False
        yield beat + SWING, True


def build(ctx):
    last_main = ctx.bars("main")[-1]
    for bar in ctx.bars():
        section = ctx.section_at(bar).name
        i = ctx.bar_in_section(bar)
        alt = i % 2 == 1

        if section == "intro":
            if i < 2:
                continue
            ctx.add(KICK, bar, 0.5, 100)
            ctx.add(KICK, bar + 2 + SWING, 0.5, 88)
            for t, off in eighths():
                ctx.add(HAT, bar + t, 0.1, 42 if off else 58)
            continue

        if section == "outro":
            if i == 3:
                ctx.add(KICK, bar, 0.5, 105)
                continue
            ctx.add(KICK, bar, 0.5, 104)
            ctx.add(KICK, bar + 2 + SWING, 0.5, 90)
            for beat in (1, 3):
                ctx.add(RIM, bar + beat, 0.1, 80)
            if i < 2:
                for t, off in eighths():
                    ctx.add(HAT, bar + t, 0.1, 40 if off else 55)
            continue

        # main
        if i == 0:
            ctx.add(CRASH, bar, 1, 70)
        ctx.add(KICK, bar, 0.5, 112)
        ctx.add(KICK, bar + 2 + SWING, 0.5, 98)
        if alt:
            ctx.add(KICK, bar + 1 + SWING, 0.5, 84)

        fill = bar == last_main
        for beat in (1, 3) if not fill else (1,):
            ctx.add(SNARE, bar + beat, 0.25, 104)

        # Ghost snares: one before the backbeat, another where the open hat is not.
        ctx.add(SNARE, bar + 2 + 1 / 3, 0.1, 38)
        if not alt and not fill:
            ctx.add(SNARE, bar + 3 + SWING, 0.1, 44)

        for t, off in eighths():
            if fill and t >= 2:
                break
            if alt and t == 3 + SWING:
                ctx.add(OPEN_HAT, bar + t, 0.3, 70)
                continue
            accent = 72 if t in (0, 2) else 62
            ctx.add(HAT, bar + t, 0.1, 50 if off else accent)

        # Fill: snare triplets with a crescendo, then two toms into the outro.
        if fill:
            for s in range(4):
                ctx.add(SNARE, bar + 2 + s / 3, 0.1, 60 + s * 10)
            ctx.add(TOM_HI, bar + 3 + 1 / 3, 0.3, 96)
            ctx.add(TOM_LO, bar + 3 + 2 / 3, 0.3, 104)

    ctx.humanise(timing=0.005, velocity=4)

"""AI-TITLE: its submodels, largest first, each to its own scale.

Every view is drawn from the model file. Redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
import math
from pathlib import Path

from _model import legend, mark, misplaced, title_block
from x2cad import Plot, bricks as b, drafting as d

MODEL = Path(__file__).parent / "../ai-NAME.mpd"
lines = MODEL.read_text().splitlines()
names = [line.split(maxsplit=2)[2] for line in lines if line.startswith("0 FILE ")][1:]
used = {name: sum(line.startswith("1 ") and line.endswith(f" {name}") for line in lines) for name in names}
submodels = {name: b.model(MODEL, name=name) for name in names if used[name] and not name.endswith(".dat")}
shown = sorted(submodels, key=lambda name: -len(submodels[name]))[:20]
wrong = {name: misplaced(MODEL, submodels[name], name) for name in shown}

plot = Plot(420, 297)
d.pens(plot, 0.25)
sheet = d.sheet(plot)
columns = math.ceil(math.sqrt(len(shown) * 1.6))
rows = math.ceil(len(shown) / columns)
wide, tall = 380 / columns, 225 / rows
for i, name in enumerate(shown):
    x, y = 30 + wide * (i % columns), 280 - tall * (i // columns + 1)
    parts = submodels[name]
    low, high = b.bounds(parts)
    plot.comment(name.removesuffix(".ldr"))
    view = b.fit(plot, d.Frame(x + 2, y + 4, wide - 6, tall - 20), parts, "iso")
    view.draw(parts, fill=True)
    mark(view, wrong[name])
    size = " x ".join(f"{(high[k] - low[k]) / b.STUD:.3g}" for k in (0, 2)) + f" studs, {(high[1] - low[1]) / b.PLATE:.3g} plates"
    title = f"{used[name]} x {name}"[: int((wide - 6) / 0.7 / 1.8)]  # Shrinks to 1.8 mm, then is cut
    plot.text((x + 2, y + tall - 3), title, size=min(2.5, (wide - 6) / len(title) / 0.7))
    plot.text((x + 2, y + tall - 7), f"{len(parts)} parts, {view.ratio}", size=2)
    plot.text((x + 2, y + tall - 11), size, size=2)

legend(plot, sum(wrong.values(), []))
title_block(plot, sheet, "SUBMODELS", b.model(MODEL), "AI-TITLE", "AI-CREDIT",
            SHOWN=f"{len(shown)} OF {len(submodels)}", UNITS="STUDS AND PLATES")

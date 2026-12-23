"""AI-TITLE: its submodels, largest first, each to its own scale.

Every view is drawn from the model file. Redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
import math
from pathlib import Path

from x2cad import Plot, bricks as b, drafting as d

MODEL = Path(__file__).parent / "../ai-NAME.mpd"
lines = MODEL.read_text().splitlines()
names = [line.split(maxsplit=2)[2] for line in lines if line.startswith("0 FILE ")][1:]
used = {name: sum(line.startswith("1 ") and line.endswith(f" {name}") for line in lines) for name in names}
submodels = {name: b.model(MODEL, name=name) for name in names if used[name] and not name.endswith(".dat")}
shown = sorted(submodels, key=lambda name: -len(submodels[name]))[:20]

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
    view = b.fit(plot, d.Frame(x + 2, y + 4, wide - 6, tall - 16), parts, "iso")
    view.draw(parts, fill=True)
    size = " x ".join(f"{(high[k] - low[k]) / 20:.3g}" for k in (0, 2))
    title = f"{used[name]} x {name}"[: int((wide - 6) / 0.7 / 1.8)]  # Shrinks to 1.8 mm, then is cut
    plot.text((x + 2, y + tall - 3), title, size=min(2.5, (wide - 6) / len(title) / 0.7))
    plot.text((x + 2, y + tall - 7), f"{len(parts)} parts, {size} studs, {view.ratio}", size=2)

plot.comment("Title block", id="title-block")
fields = {"SHEET": "SUBMODELS", "SHOWN": f"{len(shown)} OF {len(submodels)}", "COORDINATES": "LDU", "PART DATA": "LDRAW, CC BY 4.0"}
d.title_block(plot, sheet.frame, "AI-TITLE", fields, subtitle="AI-CREDIT")

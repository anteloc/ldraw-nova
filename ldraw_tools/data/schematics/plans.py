"""AI-TITLE: the inside, in three floor plans.

Every view is drawn from the model file. Move the cuts to where they show how it is built,
then redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
from pathlib import Path

from x2cad import Plot, bricks as b, drafting as d

MODEL = Path(__file__).parent / "../ai-NAME.mpd"
build = b.model(MODEL)  # LDU, y down. One submodel: b.model(MODEL, name="tower.ldr")
low, high = b.bounds(build)

# Where to cut, in LDU: 6 above a joint between parts, clear of the studs in it.
PLANS_Y = [round((high[1] - part * (high[1] - low[1])) / 8) * 8 + 2 for part in (0.15, 0.5, 0.85)]
STUDS = None if len(build) < 5000 else False  # None: where the scale allows. They slow down a large model

plot = Plot(420, 297)
d.pens(plot, 0.25)
sheet = d.sheet(plot)
for x, at in zip((40, 167, 294), PLANS_Y):
    plot.comment(f"Plan at Y {at}", id=f"plan-y{at}")
    view = b.fit(plot, d.Frame(x, 64, 104, 200), build, "top")
    view.stud_grid(build)
    view.section(build, at, studs=STUDS)
    view.title((x, 270), f"CUT AT Y = {at}")

plot.comment("Title block", id="title-block")
fields = {"SHEET": "PLANS", "PARTS": len(build), "COORDINATES": "LDU", "PART DATA": "LDRAW, CC BY 4.0"}
d.title_block(plot, sheet.frame, "AI-TITLE", fields, subtitle="AI-CREDIT")

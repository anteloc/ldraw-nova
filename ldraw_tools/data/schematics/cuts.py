"""AI-TITLE: the inside, in two upright cuts.

Every view is drawn from the model file. Move the cuts to where they show how it is built,
then redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
from pathlib import Path

from x2cad import Plot, bricks as b, drafting as d

MODEL = Path(__file__).parent / "../ai-NAME.mpd"
build = b.model(MODEL)  # LDU, y down. One submodel: b.model(MODEL, name="tower.ldr")
low, high = b.bounds(build)

# Where to cut, in LDU: through studs, never along the joint between two parts.
CUT_X = round((low[0] + high[0]) / 40) * 20 + 5
CUT_Z = round((low[2] + high[2]) / 40) * 20 + 5

plot = Plot(420, 297)
d.pens(plot, 0.25)
sheet = d.sheet(plot)
for look, axis, at, x in [("left", "X", CUT_X, 40), ("front", "Z", CUT_Z, 234)]:
    plot.comment(f"Cut at {axis} {at}", id=f"cut-{axis.lower()}{at}")
    view = b.fit(plot, d.Frame(x, 64, 164, 200), build, look)
    view.stud_grid(build)
    view.section(build, at)
    view.title((x, 270), f"CUT AT {axis} = {at}")

plot.comment("Title block", id="title-block")
fields = {"SHEET": "CUTS", "PARTS": len(build), "COORDINATES": "LDU", "PART DATA": "LDRAW, CC BY 4.0"}
d.title_block(plot, sheet.frame, "AI-TITLE", fields, subtitle="AI-CREDIT")

"""AI-TITLE: the design in magenta over the built model.

The design is a draft: each difference should be a decision, not an accident. Redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
import sys
from pathlib import Path

from x2cad import Plot, bricks as b, drafting as d

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../design"))
from design import build as design

built = b.model(HERE / "../ai-NAME.mpd")

plot = Plot(420, 297)
d.pens(plot, 0.18)
sheet = d.sheet(plot)
views = {"FRONT": ("front", d.Frame(45, 170, 160, 80)), "FROM THE LEFT": ("left", d.Frame(235, 170, 160, 80)),
         "TOP": ("top", d.Frame(45, 65, 160, 80))}
scale = min(b.fit(plot, area, design + built, look).scale for look, area in views.values())
for name, (look, area) in views.items():
    plot.comment(name, id=look)
    view = b.fit(plot, area, design + built, look, scale=scale)
    d.pens(plot, 0.18)
    view.draw(built, fill=True)
    plot.pen(d.THIN, color="magenta", width=0.18)
    plot.pen(d.THICK, color="magenta", width=0.35)
    view.draw(design)
    d.pens(plot, 0.18)
    view.title((area.x, area.y + area.height + 6), name)

plot.comment("Title block", id="title-block")
d.title_block(plot, sheet.frame, "AI-TITLE", {"SHEET": "COMPARE", "MAGENTA": "THE DESIGN", "PARTS BUILT": len(built),
              "PARTS DESIGNED": len(design), "PART DATA": "LDRAW, CC BY 4.0"}, subtitle="AI-CREDIT")

"""AI-TITLE: the front, the left side and the top to one scale, and a view at an angle.

Every view is drawn from the model file. Redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
from pathlib import Path

from _model import from_corner, legend, mark, misplaced, title_block
from x2cad import Plot, bricks as b, drafting as d

MODEL = Path(__file__).parent / "../ai-NAME.mpd"
SUBMODEL = None  # Or one of its submodels: "tower.ldr"
build = from_corner(MODEL, SUBMODEL)  # LDU, y down
wrong = misplaced(MODEL, build, SUBMODEL)

low, high = b.bounds(build)
width, height, depth = (0.4 * (end - start) for start, end in zip(low, high))  # mm at 1:1
GAP, LEFT, TOP = 36, 45, 258
scale = next(s for s in b.SCALES if (width + depth) * s + GAP < 355 and (height + depth) * s + GAP < 230)

plot = Plot(420, 297)
d.pens(plot, 0.35 if scale >= 1 / 2 else 0.18)
sheet = d.sheet(plot)


def view(name, look, x, y):
    """A straight view with its top left corner at (x, y) on the sheet."""
    plot.comment(name, id=look)
    v = b.View(plot, (0, 0), scale, look)
    corners = [v(low), v(high)]
    v.origin = x - min(c[0] for c in corners), y - max(c[1] for c in corners)
    v.stud_grid(build, units="plates")
    v.draw(build, fill=True)
    mark(v, wrong)
    v.title((x, y + 6), name)


beside = LEFT + width * scale + GAP
under = TOP - height * scale - GAP
view("FRONT", "front", LEFT, TOP)
view("FROM THE LEFT", "left", beside, TOP)
view("TOP", "top", LEFT, under)

# The angled view takes the larger free area: right of the straight views, or under the left one.
x = beside + depth * scale + GAP
areas = [d.Frame(x, 55, 400 - x, 195), d.Frame(beside, 50, 400 - beside, under - 50)]
area = max((a for a in areas if a.width > 20 and a.height > 20), key=lambda a: min(a.width, a.height))
plot.comment("At an angle", id="angle")
angle = b.fit(plot, area, build, "iso")
angle.draw(build, fill=True)
mark(angle, wrong)
angle.title((area.x, area.y + area.height + 6), "FROM THE FRONT RIGHT")

legend(plot, wrong)
title_block(plot, sheet, "OVERVIEW", build, "AI-TITLE", "AI-CREDIT", UNITS="STUDS AND PLATES")

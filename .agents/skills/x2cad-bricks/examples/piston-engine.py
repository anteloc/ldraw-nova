"""A two-cylinder LEGO Technic engine on an A3 sheet: front view, section, gears and parts list.

Everything about the engine is in LDU, in LDraw coordinates: x to the right, y down and z to
the back. The crankshaft turns about the z axis, through (0, 0). Technic holes, axles and pins
are 20 LDU apart, and gears mesh at 1.25 LDU per tooth of both.
Part shapes come from the LDraw Parts Library (ldraw.org), licensed CC BY 4.0.
"""

import math

from x2cad import Plot
from x2cad import bricks as b
from x2cad import drafting as d
from x2cad.geometry import Frame

THROW = 10  # From the crankshaft's axis to a crank pin.
ROD = 40  # From a crank pin to the piston's pin.
FIRST, SECOND = -40, 0  # The z of the cylinders.
GREY, LIGHT = "dark bluish grey", "light bluish grey"


def spin(angle):
    """A rotation about the z axis, for gears and axles along it."""
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return (c, -s, 0, s, c, 0, 0, 0, 1)


# The design. Axles and pins lie along x in the library, so turn=90 points them along z.
cylinders, pistons, rods = [], [], []
for z, pin in ((FIRST, THROW), (SECOND, -THROW)):  # One piston is down when the other is up.
    cylinders.append(b.part("2850b", (0, -66, z), LIGHT))
    rods.append(b.part("2852", (0, pin, z), LIGHT, turn=180))
    pistons.append(b.part("2851", (0, pin - ROD, z), "yellow"))

QUARTER = (0, 1, 0, -1, 0, 0, 0, 0, 1)  # Crank pins straight below or above the axis.
crank = [
    b.part("2853a", (0, 0, FIRST), "tan", matrix=QUARTER),
    b.part("2854", (0, 0, (FIRST + SECOND) / 2), "tan", matrix=(0, 1, 0, 1, 0, 0, 0, 0, -1)),
    b.part("3704", (0, -THROW, SECOND), "black", turn=90),
    b.part("2853a", (0, -THROW, SECOND + 30), "tan", matrix=QUARTER),
]

frame = [b.part("60484", (0, 0, 30), GREY, matrix=(-1, 0, 0, 0, 0, -1, 0, -1, 0))]
frame += [b.part("32523", (x, -20, -70), GREY, up="front", turn=0) for x in (-20, 20)]
frame += [b.part("3894", (0, -10, -90), GREY)]
pins = [b.part("2780", (x, -40, z), "black", turn=90) for x in (-20, 20) for z in (-60, -20, 20)]
pins += [b.part("2780", (x, 0, -80), "black", turn=90) for x in (-20, 20)]

wheel = b.part("3648b", (0, 0, -110), "dark red")
pinion = b.part("3647", (40, 0, -110), "dark red", matrix=spin(22.5))  # A tooth meets a gap.
shafts = [
    b.part("3705", (0, 0, -90), "black", turn=90),
    b.part("3705", (40, 0, -90), "black", matrix=(0, 0, 1, 0, 1, 0, -1, 0, 0)),
]
bushes = [b.part("3713", (x, 0, -70), LIGHT) for x in (0, 40)]
engine = [*cylinders, *pistons, *rods, *crank, *frame, *pins, wheel, pinion, *shafts, *bushes]

# The sheet

plot = Plot(420, 297)
plot.comment("Sheet frame and title block", id="sheet")
d.pens(plot, 0.5)
sheet = d.sheet(plot)
d.title_block(
    plot,
    sheet.frame,
    "TWO-CYLINDER PISTON ENGINE",
    [
        ("DRAWING", "PE-01"),
        ("SCALE", "AS SHOWN"),
        ("UNITS", "DIMENSIONS IN LDU"),
        ("SHEET", "1 / 1  A3"),
        ("PARTS", str(len(engine))),
        ("GEARS", "8 : 24"),
        ("SHAPES", "LDRAW.ORG CC BY 4.0"),
    ],
)

plot.comment("Front view", id="front")
front = b.View(plot, (90, 219), 2)
front.draw(engine)
front.title((40, 169), "FRONT")

plot.comment("Front view dimensions", id="front-dims")
front.cutting_plane((0, 45), (0, -78), "A", look="left")
front.linear((-60, -10), (60, -10), -42, axis="x", at=0.25)
front.linear((60, 14), (60, -70), 10, axis="y")

plot.comment("Section A-A along the crankshaft", id="section")
section = b.View(plot, (290, 219), 2, look="right")
section.section(engine, 0, uncut=[*pistons, *rods, *crank, *pins, *shafts])
section.title((180, 169), "SECTION A-A", f"STROKE {2 * THROW}, CRANK THROW {THROW}")

plot.comment("Section center lines and dimensions", id="section-dims")
section.center_line((-130, 0), (50, 0))
for z, pin in ((FIRST, THROW), (SECOND, -THROW)):
    section.center_line((z, -70), (z, pin))
section.chain([(-110, 32), (-90, 14), (FIRST, 20), (SECOND, 0), (30, 9)], -14)
section.linear((50, 0), (50, -THROW), 12, axis="y")
crowns = [(z, pin - ROD - 16) for z, pin in ((FIRST, THROW), (SECOND, -THROW))]
section.linear(*crowns, 88, axis="y")

plot.comment("Section item numbers", id="section-items")
shown = [*cylinders, *pistons, *rods, *crank, *frame, wheel, shafts[0], bushes[0]]
section.number(shown, engine, y=281, balloons=True)

plot.comment("Gears", id="gears")
gears = b.View(plot, (78, 100), 2)
gears.draw([wheel, pinion, *shafts])
gears.title((40, 42), "GEARS")

plot.comment("Gear pitch circles and dimensions", id="gears-dims")
for x, teeth in ((0, 24), (40, 8)):
    gears.pitch_circle((x, 0), teeth)
    gears.center_mark((x, 0), b.TOOTH * teeth)
gears.linear((0, 0), (40, 0), 34, axis="x")
gears.leader((-21, 21), (50, 62), "24 TEETH")
gears.leader((40, 10), (118, 72), "8 TEETH")

plot.comment("Isometric view", id="iso")
iso = b.fit(plot, Frame(145, 44, 140, 118), engine, "iso")
iso.draw(engine, fill=True)
iso.title((148, 152), "ISOMETRIC")

plot.comment("Parts list", id="parts")
b.parts_list(plot, (292, 160), engine, size=2, row=5)
b.check(plot, engine)

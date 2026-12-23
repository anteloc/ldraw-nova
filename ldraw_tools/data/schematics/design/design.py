"""The design, drawn before any part is chosen. Replace this radio with your subject.

Every number a builder needs is in this file: positions are LDU as in the plan (x to the right, y down, z to
the back; the front faces -Z). Put a size used twice in a variable, so that all views change together.
Redraw: ./ldraw-agent schematics PATH/design
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _sheet import BRICK, PLATE, STUD, Panel, arc, area, box, curve, mirror, move, sheet

TITLE = "Table radio"
CREDIT = "Design by AGENT AND MODEL, VERSION"

# LDraw colour names and their RGB: ./ldraw-agent colours red
PALETTE = {"reddish brown": "#5F3109", "tan": "#DEC69C", "gold": "#AA7F2E", "black": "#1B2A34"}

# The real subject in mm, and the scale. Every main size follows from it, so the proportions are right.
REAL_WIDTH, REAL_DEPTH, REAL_HEIGHT = 300, 170, 230
SCALE = 10 * STUD / REAL_WIDTH  # LDU per mm: the model is 10 studs wide
WIDTH = 10
DEPTH = round(REAL_DEPTH * SCALE / STUD)  # Studs
HEIGHT = round(REAL_HEIGHT * SCALE / BRICK)  # Bricks
FOOT = PLATE / BRICK

# Shapes, from back to front: (name, colour, points) or (name, colour, points, note).
half = curve((0, -HEIGHT * BRICK), (3 * STUD, -HEIGHT * BRICK), (4.6 * STUD, -(HEIGHT - 0.6) * BRICK),
             (5 * STUD, -(HEIGHT - 2) * BRICK), (5 * STUD, -(HEIGHT - 2) * BRICK), (5 * STUD, -FOOT * BRICK))
body = move(half + mirror(half), across=5 * STUD)
dial = (7.5 * STUD, -3.75 * BRICK)

FRONT = [
    ("BODY", "reddish brown", body, "rounded top edges"),
    ("SPEAKER", "tan", box(1, 2, 5, 5), "recessed 1 plate, grille of tiles"),
    ("DIAL", "gold", arc(dial, 1.25 * STUD), "round, stands out 1 plate"),
    *[("KNOB", "black", arc((x * STUD, -1.25 * BRICK), 0.5 * STUD), "turns") for x in (6.5, 8.5)],
    *[("FOOT", "black", box(x, 0, x + 2, FOOT)) for x in (1, 7)],
    ("", "axis", [(dial[0] - 40, dial[1]), (dial[0] + 40, dial[1])]),
    ("", "axis", [(dial[0], dial[1] - 40), (dial[0], dial[1] + 40)]),
]
LEFT = [
    ("BODY", "reddish brown", box(0, FOOT, DEPTH, HEIGHT)),
    ("KNOB", "black", box(-0.5, 0.83, 0, 1.67)),
    ("DIAL", "gold", box(-PLATE / STUD, 2.7, 0, 4.8)),
]
TOP = [
    ("BODY", "reddish brown", area(0, 0, WIDTH, DEPTH)),
    *[("KNOB", "black", area(x - 0.5, -0.5, x + 0.5, 0)) for x in (6.5, 8.5)],
]

# What the sheets show. `across` and `up` are the places to dimension, in studs and bricks.
PANELS = {
    "FRONT": Panel("front", FRONT, across=(0, 1, 5, WIDTH), up=(0, 2, 5, HEIGHT)),
    "FROM THE LEFT": Panel("left", LEFT, across=(0, DEPTH), up=(0, HEIGHT)),
    "TOP": Panel("top", TOP, across=(0, WIDTH), up=(0, DEPTH)),
}

plot = sheet(TITLE, "DESIGN", {name: p for name, p in PANELS.items() if p.cut is None}, PALETTE, credit=CREDIT)

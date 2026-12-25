"""The sketch: outline, main sizes and what makes the subject recognizable. Replace this radio with yours.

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
PALETTE = {"reddish brown": "#5F3109", "tan": "#DEC69C", "gold": "#AA7F2E"}

# The real subject in mm, and the scale. Every main size follows from it, so the proportions are right.
REAL_WIDTH, REAL_DEPTH, REAL_HEIGHT = 300, 170, 230
WIDTH = 10  # Studs
SCALE = WIDTH * STUD / REAL_WIDTH  # LDU per mm
DEPTH = round(REAL_DEPTH * SCALE / STUD)  # Studs
HEIGHT = round(REAL_HEIGHT * SCALE / BRICK)  # Bricks

# Shapes, from back to front: (name, colour, points) or (name, colour, points, note).
half = curve((0, -HEIGHT * BRICK), (3 * STUD, -HEIGHT * BRICK), (4.6 * STUD, -(HEIGHT - 0.6) * BRICK),
             (5 * STUD, -(HEIGHT - 2) * BRICK), (5 * STUD, -(HEIGHT - 2) * BRICK), (5 * STUD, 0))
FRONT = [
    ("BODY", "reddish brown", move(half + mirror(half), across=5 * STUD), "rounded top edges"),
    ("SPEAKER", "tan", box(1, 2, 5, 5)),
    ("DIAL", "gold", arc((7.5 * STUD, -3.75 * BRICK), 1.25 * STUD)),
]
LEFT = [("BODY", "reddish brown", box(0, 0, DEPTH, HEIGHT)), ("DIAL", "gold", box(-PLATE / STUD, 2.7, 0, 4.8))]
TOP = [("BODY", "reddish brown", area(0, 0, WIDTH, DEPTH))]

# What the sheet shows. `across` and `up` are the places to dimension, in studs and bricks.
PANELS = {
    "FRONT": Panel("front", FRONT, across=(0, WIDTH), up=(0, HEIGHT)),
    "FROM THE LEFT": Panel("left", LEFT, across=(0, DEPTH), up=(0, HEIGHT)),
    "TOP": Panel("top", TOP, across=(0, WIDTH), up=(0, DEPTH)),
}

plot = sheet(TITLE, "DESIGN", PANELS, PALETTE, credit=CREDIT)

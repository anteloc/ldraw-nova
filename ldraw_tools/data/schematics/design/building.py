"""The sketch: rooms, outline and main sizes. Replace this small shop with your building.

It is designed from the rooms outwards: rooms give the floor plans, walls and floors around them the outside.
Positions are LDU as in the plan (x to the right, y down, z to the back; the front faces -Z).
Redraw: ./ldraw-agent schematics PATH/design --floors
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _sheet import BRICK, PLATE, Panel, area, box, sheet

TITLE = "Corner shop"
CREDIT = "Design by AGENT AND MODEL, VERSION"

# LDraw colour names and their RGB: ./ldraw-agent colours red
PALETTE = {"dark red": "#720012", "white": "#F4F4F4", "trans light blue": "#AEE9EF", "dark green": "#00451A"}

# Rooms: studs inside the walls. The largest storey decides the outside.
SHOP, KITCHEN, INSIDE_DEPTH, WALL = 14, 7, 12, 1
WIDTH = WALL + SHOP + WALL + KITCHEN + WALL
DEPTH = WALL + INSIDE_DEPTH + WALL

# Heights in bricks: a floor is two plates, and a storey is 26/3 clear plus the floor above.
FLOOR = 2 * PLATE / BRICK
PITCH = 26 / 3 + FLOOR
LEVEL = [FLOOR + i * PITCH for i in range(3)]  # Top of each floor, and of the roof
PARAPET = LEVEL[-1] + 2


def outline(length):
    """What every side shows, from back to front."""
    return [("WALLS", "dark red", box(0, 0, length, LEVEL[-1])),
            ("CORNICE", "white", box(-0.5, LEVEL[-1], length + 0.5, PARAPET))]


def plan(*rooms):
    """A floor plan: the rooms, (name, x0, z0, x1, z1) in studs, cut out of the walls."""
    return [("", "cut", area(0, 0, WIDTH, DEPTH)),
            *[shape for name, *place in rooms for shape in (("", "white", area(*place)), (name, "room", area(*place)))]]


FRONT = [*outline(WIDTH),
         ("DOOR", "dark green", box(2, LEVEL[0], 6, LEVEL[0] + 6)),
         ("SHOP WINDOW", "trans light blue", box(8, LEVEL[0] + 1, 14, LEVEL[0] + 6)),
         *[("WINDOW", "trans light blue", box(x, LEVEL[1] + 2, x + 4, LEVEL[1] + 7)) for x in (2, 10, 18)]]
inner = WALL + SHOP  # The wall between the rooms
stairs = "STAIRS", 4, 10, 14, 13  # About one stud forward per brick up
GROUND = plan(("SHOP", 1, 1, inner, 13), ("KITCHEN", inner + 1, 1, WIDTH - 1, 13), stairs)
FIRST = plan(("LIVING ROOM", 1, 1, inner, 13), ("BEDROOM", inner + 1, 1, WIDTH - 1, 13), stairs)

# What the sheet shows. `across` and `up` are the places to dimension; `cut` is the LDU height at which a floor
# plan cuts the model, 4 bricks above its floor.
PANELS = {
    "FRONT": Panel("front", FRONT, across=(0, WIDTH), up=(0, *LEVEL, PARAPET)),
    "FROM THE LEFT": Panel("left", outline(DEPTH), across=(0, DEPTH), up=(0, PARAPET)),
    **{name: Panel("top", shapes, across=(0, WIDTH), up=(0, DEPTH), cut=-(LEVEL[i] + 4) * BRICK + 2)
       for i, (name, shapes) in enumerate({"GROUND FLOOR": GROUND, "FIRST FLOOR": FIRST}.items())},
}

plot = sheet(TITLE, "DESIGN", PANELS, PALETTE, credit=CREDIT)

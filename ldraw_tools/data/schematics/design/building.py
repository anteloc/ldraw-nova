"""The design, drawn before any part is chosen. Replace this small shop with your building.

It is designed from the rooms outwards: rooms give the floor plans, walls and floors are added to them, and
OPENINGS puts each door and window in its floor plan and its facade at once. Positions are LDU as in the plan
(x to the right, y down, z to the back; the front faces -Z). Redraw: ./ldraw-agent schematics PATH/design
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _sheet import BRICK, PLATE, STUD, Panel, arc, area, box, curve, mirror, move, sheet

TITLE = "Corner shop"
CREDIT = "Design by AGENT AND MODEL, VERSION"

# LDraw colour names and their RGB: ./ldraw-agent colours red
PALETTE = {"dark red": "#720012", "white": "#F4F4F4", "dark bluish grey": "#646464", "trans light blue": "#AEE9EF",
           "dark green": "#00451A", "reddish brown": "#5F3109", "tan": "#DEC69C"}

# 1. Rooms: studs inside the walls. The largest storey decides the outside.
SHOP, KITCHEN, INSIDE_DEPTH = 14, 7, 12
WALL = 1
WIDTH = WALL + SHOP + WALL + KITCHEN + WALL
DEPTH = WALL + INSIDE_DEPTH + WALL

# 2. Heights in bricks: a floor is two plates, and a storey is its clear height plus the floor above.
FLOOR = 2 * PLATE / BRICK
CLEAR = 26 / 3  # Doors are 6 high; a figure is 4 to 5
PITCH = CLEAR + FLOOR
STOREYS = "GROUND FLOOR", "FIRST FLOOR"
LEVEL = [FLOOR + i * PITCH for i in range(len(STOREYS) + 1)]  # Top of each floor, and of the roof
PARAPET = LEVEL[-1] + 2

# 3. Doors and windows: (storey, side, name, start, width, sill above the floor, height, note).
# `start` is in studs from x = 0 for front and back, from z = 0 for left and right.
OPENINGS = [
    (0, "front", "DOOR", 2, 4, 0, 6, "recessed 1 stud"),
    (0, "front", "SHOP WINDOW", 8, 6, 1, 5, ""),
    (0, "back", "BACK DOOR", 18, 4, 0, 6, ""),
    (0, "left", "WINDOW", 5, 4, 1, 5, ""),
    *[(1, "front", "WINDOW", x, 4, 2, 5, "sill and surround") for x in (2, 10, 18)],
    (1, "back", "WINDOW", 4, 4, 2, 5, ""),
    (1, "left", "WINDOW", 5, 4, 2, 5, ""),
]

# 4. The stairs: along the back wall, from x = 14 up to x = 4, one step per stud, 3 wide. They keep clear of
# the doors, and the opening above them leaves room for a figure's head.
STAIR_FOOT, STAIR_HEAD, STAIR_Z = 14, 4, 10


def facade(side, length):
    """Wall, bands and openings of one side."""
    shapes = [("WALL", "dark red", box(0, FLOOR, length, LEVEL[-1])),
              ("PLINTH", "dark bluish grey", box(0, 0, length, FLOOR)),
              ("CORNICE", "white", box(-0.5, LEVEL[-1], length + 0.5, LEVEL[-1] + 1), "stands out half a stud"),
              ("PARAPET", "dark red", box(0, LEVEL[-1] + 1, length, PARAPET))]
    for storey, where, name, start, width, sill, height, note in OPENINGS:
        if where == side:
            low = LEVEL[storey] + sill
            colour = "dark green" if "DOOR" in name else "trans light blue"
            shapes += [("", "white", box(start - 0.5, max(low - 0.5, FLOOR), start + width + 0.5, low + height + 0.5)),
                       (name, colour, box(start, low, start + width, low + height), note)]
    return shapes


def walls(storey):
    """Outer walls with a gap at every opening, and glass or a door swing in the gap."""
    shapes = []
    for side, length in (("front", WIDTH), ("back", WIDTH), ("left", DEPTH), ("right", DEPTH)):
        def strip(start, end, thick=WALL, inset=0):
            if side in ("front", "back"):
                z = inset if side == "front" else DEPTH - inset - thick
                return area(start, z, end, z + thick)
            x = inset if side == "left" else WIDTH - inset - thick
            return area(x, start, x + thick, end)

        at = 0
        for _, _, name, start, width, *_ in sorted((o for o in OPENINGS if o[:2] == (storey, side)), key=lambda o: o[3]):
            shapes += [("", "cut", strip(at, start)), (name, "trans light blue" if "WINDOW" in name else "dark green",
                                                      strip(start, start + width, 0.3, 0.35))]
            at = start + width
        shapes.append(("", "cut", strip(at, length)))
    return shapes


def swing(x, z, radius, start, sweep):
    """The path of a door that turns about (x, z), in studs."""
    path = [(px, 2 * z * STUD - pz) for px, pz in arc((x * STUD, z * STUD), radius * STUD, start, sweep)]
    return ("", "thin", [(x * STUD, z * STUD), *path])


def note(text, x, z):
    """A name written on a floor plan, in studs."""
    return (text, "label", [(x * STUD, z * STUD)])


inner = WALL + SHOP  # The wall between the rooms, with a door 4 wide near the front
well = area(STAIR_HEAD, STAIR_Z, STAIR_FOOT, STAIR_Z + 3)
GROUND = [("SHOP", "room", area(1, 1, inner, 9)), ("KITCHEN", "room", area(inner + 1, 1, WIDTH - 1, 13)),
          *walls(0), ("INNER WALL", "cut", area(inner, 1, inner + 1, 2)), ("INNER WALL", "cut", area(inner, 6, inner + 1, 13)),
          ("STAIRS", "tan", well, "up to the left"),
          *[("", "tan", area(x, STAIR_Z, x + 1, STAIR_Z + 3)) for x in range(STAIR_HEAD, STAIR_FOOT)],
          ("COUNTER", "reddish brown", area(8, 7, 14, 9), "3 bricks high"),
          ("STOVE", "dark bluish grey", area(21, 3, 23, 6)), swing(2, 1, 4, 0, 90),
          note("UP", 9, 11.5), note("COUNTER", 11, 8), note("STOVE", 22, 4.5)]
FIRST = [("LIVING ROOM", "room", area(1, 1, inner, 9)), ("BEDROOM", "room", area(inner + 1, 1, WIDTH - 1, 13)),
         *walls(1), ("INNER WALL", "cut", area(inner, 1, inner + 1, 2)), ("INNER WALL", "cut", area(inner, 6, inner + 1, 13)),
         ("STAIR OPENING", "white", well, "railing on the room side"),
         ("BED", "tan", area(19, 8, 23, 13)), ("TABLE", "reddish brown", area(2, 3, 5, 7)),
         note("BED", 21, 10.5), note("TABLE", 3.5, 5), note("DOWN", 9, 11.5)]

rise = PITCH / (STAIR_FOOT - STAIR_HEAD)
flight = [(STAIR_FOOT * STUD, -LEVEL[0] * BRICK)]
for i in range(STAIR_FOOT - STAIR_HEAD):
    x, up = (STAIR_FOOT - i) * STUD, -(LEVEL[0] + (i + 1) * rise) * BRICK
    flight += [(x, up), (x - STUD, up)]
flight.append((STAIR_HEAD * STUD, -LEVEL[0] * BRICK))
SECTION = [("FLOOR", "cut", box(0, 0, WIDTH, FLOOR)), ("ROOF", "cut", box(0, LEVEL[-1] - FLOOR, WIDTH, LEVEL[-1])),
           *[("FLOOR", "cut", box(x0, LEVEL[1] - FLOOR, x1, LEVEL[1])) for x0, x1 in ((0, STAIR_HEAD), (STAIR_FOOT, WIDTH))],
           *[("", "cut", box(x, LEVEL[0], x + WALL, PARAPET)) for x in (0, WIDTH - WALL)],
           *[("", "cut", box(inner, low, inner + 1, low + CLEAR)) for low in LEVEL[:-1]],
           ("STAIRS", "tan", flight, f"{STAIR_FOOT - STAIR_HEAD} steps")]

TOP = [("CORNICE", "white", area(-0.5, -0.5, WIDTH + 0.5, DEPTH + 0.5)), ("PARAPET", "dark red", area(0, 0, WIDTH, DEPTH)),
       ("ROOF", "dark bluish grey", area(1, 1, WIDTH - 1, DEPTH - 1), "flat, walkable")]

# What the sheets show. `across` and `up` are the places to dimension; `cut` is where a floor plan or section
# cuts the model, in LDU: 4 bricks above each floor, and z through the stairs.
heights = (0, *LEVEL, PARAPET)
PANELS = {
    "FRONT": Panel("front", facade("front", WIDTH), across=(0, 2, 6, 8, 14, WIDTH), up=heights),
    "FROM THE LEFT": Panel("left", facade("left", DEPTH), across=(0, 5, 9, DEPTH), up=heights),
    "BACK": Panel("back", facade("back", WIDTH), across=(0, WIDTH), up=(0, PARAPET)),
    "TOP": Panel("top", TOP, across=(0, WIDTH), up=(0, DEPTH)),
    **{name: Panel("top", shapes, across=(0, 1, inner, inner + 1, WIDTH - 1, WIDTH), up=(0, 1, 13, DEPTH), cut=-(LEVEL[i] + 4) * BRICK + 2)
       for i, (name, shapes) in enumerate(zip(STOREYS, (GROUND, FIRST)))},
    "SECTION": Panel("front", SECTION, across=(0, STAIR_HEAD, STAIR_FOOT, WIDTH), up=heights, cut=(STAIR_Z + 1) * STUD + 5),
}

plot = sheet(TITLE, "DESIGN", {name: p for name, p in PANELS.items() if p.cut is None}, PALETTE, credit=CREDIT)

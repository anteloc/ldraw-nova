"""A LEGO townhouse on an A3 sheet: facade, side elevation, floor plan, layers and parts list.

Everything about the house is in LDU, in LDraw coordinates: x to the right, y down and z to
the back. The ground is y = 0, so a brick on it is at y = -24. One design feeds every view.
Part shapes come from the LDraw Parts Library (ldraw.org), licensed CC BY 4.0.
"""

from itertools import chain
from pathlib import Path

from x2cad import Plot
from x2cad import bricks as b
from x2cad import drafting as d
from x2cad.geometry import Frame

HERE = Path(__file__).parent
STUD, BRICK, PLATE = b.STUD, b.BRICK, b.PLATE  # 20, 24 and 8 LDU.
LOWER, UPPER, ROOF, FRAMES = "tan", "dark red", "dark bluish grey", "white"
LENGTHS = {8: "3008", 6: "3009", 4: "3010", 3: "3622", 2: "3004", 1: "3005"}  # 1 x n bricks.

# The design


def lay(start, end, below):
    """Split the studs from start to end into bricks as (stud, length), longest first, with
    joints away from the joints `below`. Returns None when that is not possible."""
    if start == end:
        return []
    for length in LENGTHS:
        joint = start + length
        if joint == end or (joint < end and joint not in below):
            rest = lay(joint, end, below)
            if rest is not None:
                return [(start, length), *rest]
    return None


def wall(corner, studs, courses, color, *, y=0, along="x", openings=(), first_short=False):
    """A wall one stud thick, as one list of parts per course, with staggered joints.

    `corner` is the (x, z) of its lowest corner stud's center, and `y` its foot. `openings` are
    (stud, width, course, height). Every other course is one stud shorter at both ends, where
    the walls around the corner pass through, so give those walls the other `first_short`.
    """
    built, joints = [], set()
    for course in range(courses):
        short = course % 2 != first_short
        ends = [1, studs - 1] if short else [0, studs]
        for stud, width, bottom, height in openings:
            if bottom <= course < bottom + height:
                ends += [stud, stud + width]
        ends.sort()
        near = {j + k for j in joints for k in (-1, 0, 1)}
        bricks = []
        for start, end in zip(ends[::2], ends[1::2]):
            bricks += lay(start, end, near) or lay(start, end, joints) or lay(start, end, ())
        joints = {start for start, _ in bricks} - set(ends)
        parts = []
        for start, length in bricks:
            middle = (start + (length - 1) / 2) * STUD
            x, z = (middle, 0) if along == "x" else (0, middle)
            at = (corner[0] + x, y - (course + 1) * BRICK, corner[1] + z)
            parts.append(b.part(LENGTHS[length], at, color, turn=0 if along == "x" else 90))
        built.append(parts)
    return built


def window(x, y, z, turn=0):
    """A window 4 studs wide and 3 bricks high, with its glass."""
    glass = 4 if turn == 0 else -4
    return [
        b.part("60594", (x, y, z), FRAMES, turn=turn),
        b.part("60603", (x, y + 8, z + glass), "trans light blue", turn=turn),
    ]


def storey(y, courses, color, front, back):
    """Four walls that interlock at the corners, as one list of parts per course."""
    layers = zip(
        wall((-230, -70), 24, courses, color, y=y, openings=front),
        wall((-230, 150), 24, courses, color, y=y, openings=back),
        wall((-230, -70), 12, courses, color, y=y, along="z", first_short=True),
        wall((230, -70), 12, courses, color, y=y, along="z", first_short=True),
    )
    return [list(chain(*layer)) for layer in layers]


def slab(y):
    """A floor of six 6 x 8 plates."""
    return [b.part("3036", (x, y - PLATE, z), "white") for z in (-20, 100) for x in (-160, 0, 160)]


# The house is 24 x 12 studs: x from -240 to 240, and z from -80 to 160.
ground = [b.part("3811", (0, 0, 0), "green")]
ground += [b.part("87079", (0, -PLATE, z), "light bluish grey") for z in range(-300, -80, 40)]

lower = storey(
    0, 7, LOWER, [(3, 4, 2, 3), (10, 4, 0, 6), (17, 4, 2, 3)], [(6, 4, 2, 3), (14, 4, 2, 3)]
)
lower_frames = [
    b.part("60596", (0, -144, -70), FRAMES),
    b.part("60623", (-32, -144, -65), "dark green"),
]
for x, z in ((-140, -70), (140, -70), (-80, 150), (80, 150)):
    lower_frames += window(x, -120, z)

FLOOR = -7 * BRICK  # The top of the lower walls.
upper = storey(
    FLOOR - PLATE,
    6,
    UPPER,
    [(3, 4, 1, 3), (10, 4, 1, 3), (17, 4, 1, 3)],
    [(6, 4, 1, 3), (14, 4, 1, 3)],
)
upper_frames = []
for x, z in ((-140, -70), (0, -70), (140, -70), (-80, 150), (80, 150)):
    upper_frames += window(x, FLOOR - PLATE - 4 * BRICK, z)

EAVES = FLOOR - 2 * PLATE - 6 * BRICK  # The top of the plates under the roof.
roof = []
for row in range(5):  # Each row of slopes stands one stud further in.
    y = EAVES - (row + 1) * BRICK
    ends = [] if row % 2 else [(-220, "3039"), (220, "3039")]
    middles = range(-200, 201, 80) if row % 2 else range(-160, 161, 80)
    for x, number in [*ends, *((x, "3037") for x in middles)]:
        roof.append(b.part(number, (x, y, -50 + row * STUD), ROOF))
        roof.append(b.part(number, (x, y, 130 - row * STUD), ROOF, turn=180))
    if row < 4:  # The gables.
        for x in (-230, 230):
            roof.append(b.part(LENGTHS[8 - 2 * row], (x, y, 40), UPPER, turn=90))
RIDGE = EAVES - 6 * BRICK
roof += [b.part("3041", (x, RIDGE, 40), ROOF) for x in range(-200, 201, 80)]

trees = b.model(HERE / "tree.ldr", (260, 0, -200))
trees += b.model(HERE / "tree.ldr", (-260, 0, -200), turn=180)

house = [
    *ground,
    *chain(*lower),
    *lower_frames,
    *slab(FLOOR),
    *chain(*upper),
    *upper_frames,
    *slab(EAVES + PLATE),
    *roof,
    *trees,
]

# The sheet

plot = Plot(420, 297)
plot.comment("Sheet frame and title block", id="sheet")
d.pens(plot, 0.35)
sheet = d.sheet(plot)
d.title_block(
    plot,
    sheet.frame,
    "BRICK TOWNHOUSE",
    [
        ("DRAWING", "BT-01"),
        ("SCALE", "AS SHOWN"),
        ("UNITS", "DIMENSIONS IN LDU"),
        ("SHEET", "1 / 1  A3"),
        ("PARTS", str(len(house))),
        ("STUD / BRICK / PLATE", "20 / 24 / 8"),
        ("SHAPES", "LDRAW.ORG CC BY 4.0"),
    ],
)

plot.comment("Front facade", id="facade")
front = b.View(plot, (102, 172), 1 / 2)
front.stud_grid(house)
front.draw(house, fill=True)
front.title((38, 276), "FRONT FACADE")

plot.comment("Facade dimensions", id="facade-dims")
front.chain([(320, 0), (320, FLOOR), (320, EAVES), (320, RIDGE)], 6, axis="y")
front.linear((-240, RIDGE), (240, RIDGE), 5, axis="x")

plot.comment("Elevation from the left", id="side")
side = b.View(plot, (250, 172), 1 / 2, look="left")
side.stud_grid(house)
side.draw(house, fill=True)
side.title((186, 276), "LEFT SIDE")

plot.comment("Floor plan, cut through the windows", id="plan")
plan = b.View(plot, (102, 88), 1 / 2, look="top")
plan.stud_grid(house)
plan.section(house, -84, studs=False)
plan.title((38, 13), "FLOOR PLAN AT Y-84")

for course, bottom in ((1, 105), (2, 49)):
    plot.comment(f"Layer plan, course {course}", id=f"course-{course}")
    layer, below = lower[course - 1], chain(*lower[: course - 1])
    view = b.fit(plot, Frame(186, bottom, 96, 48), layer, "top", scale=front.scale)
    view.draw(layer, among=[*layer, *below], fill=True, studs=False)
    view.number(layer, house)
    view.title((200, bottom + 24), f"COURSE {course}")

plot.comment("Isometric view", id="iso")
iso = b.fit(plot, Frame(317, 176, 92, 98), house, "iso")
iso.draw(house, fill=True)
iso.title((324, 276), "ISOMETRIC")

plot.comment("Parts list", id="parts")
b.parts_list(plot, (290, 164), house, size=1.8, row=4.4)
b.check(plot, house)

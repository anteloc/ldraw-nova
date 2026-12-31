# LEGO schematics with the bricks module

All dimensions, leaders and center lines of `x2cad-drafting` work on these views. This sample places each view by hand, to line them up on an ISO sheet:

```python
from x2cad import Plot, bricks as b
from x2cad import drafting as d
from x2cad.geometry import Frame

base = [b.part("3811", (0, 0, 0), "green")]  # A 32 x 32 baseplate, with its top at y = 0
course_1 = [b.part("3001", (x, -24, 0), "red") for x in (-80, 0, 80)]
course_2 = [b.part("3001", (x, -48, 0), "red") for x in (-40, 40)]
build = base + course_1 + course_2

plot = Plot(420, 297)  # A3 landscape
d.pens(plot, 0.35)
sheet = d.sheet(plot)
plot.comment("Front", id="front")
front = b.View(plot, (110, 180), 1 / 2, "front")  # The LDraw origin at sheet (110, 180)
front.stud_grid(build)
front.draw(build, fill=True)
front.linear((-120, -24), (120, -24), 20, axis="x")  # Writes 240
front.title((46, 260), "FRONT")  # Writes FRONT  1:2
plot.comment("Layer 2", id="layer-2")
layer = b.View(plot, (110, 80), 1 / 2, "top")  # The same x and scale, so the views line up
layer.draw(course_2, among=build, fill=True, studs=False)
layer.number(course_2, build)
plot.comment("Parts list", id="parts")
b.parts_list(plot, (260, 280), build)
b.check(plot, build)
```

Two complete drawings to follow are in the `examples/` folder of this skill: `brick-townhouse.py` (facade, side, floor plan, courses, a `wall()` helper with staggered joints, a tree sub-model placed twice) and `piston-engine.py` (section along a crankshaft, gears with pitch circles, balloons).

Whoever builds it, in 3D or with bricks in hand, solves geometry and stability later. So unless the user asks for a build that must hold together, do not redesign to remove a collision, a weak joint or a gear that does not quite mesh.

## Units and coordinates

- **The build is always in LDU**: positions, sizes and search results. Dimensions and grids are too, unless you choose [studs, bricks or plates](#studs-bricks-and-plates).
- **Coordinates are LDraw's**: x to the right, **y down**, z to the back. Up is negative. Put the ground at y = 0, so a brick on it is at y = -24 and the next at -48.
- A part sits at its LDraw origin, usually the **center of its top face without studs**. Check it with `x2cad parts`: `-40 to 40, 0 to 24, -20 to 20` is a 2 x 4 brick, from its top at 0 down to 24.
- **Studs line up every 20.** Keep the edges of parts on multiples of 20: a side with an even number of studs then has its center at a multiple of 20, and a side with an odd number at 10, 30, 50 and so on.
- **Only the sheet is in millimeters**: the page, `View` origins, dimension offsets and text sizes.

### Studs, bricks and plates

People who build with physical bricks count these instead of LDU, so prefer them on sheets for builders. 3 plates = 1 brick.

| Unit | LDU | Measures | In code | In dimension text |
| --- | --- | --- | --- | --- |
| Stud | 20 | Widths and depths | `b.STUD` | `{studs}` |
| Brick | 24 | Heights | `b.BRICK` | `{bricks}` |
| Plate | 8 | Heights | `b.PLATE` | `{plates}` |

```python
b.part("3001", (4 * b.STUD, -2 * b.BRICK, 0), "red")  # Its top is 2 bricks up. Points stay in LDU.
front.stud_grid(build, units="bricks")  # Studs across, bricks up. "plates": studs across, plates up.
front.linear((-120, -48), (120, -48), 20, axis="x", text="{studs} STUDS")  # Writes 12 STUDS
front.linear((160, 0), (160, -48), 10, axis="y", text="{bricks} BRICKS = {} LDU")  # 2 BRICKS = 48 LDU
```

- Always write the unit's name after its value: a bare number on a drawing is LDU.
- Heights with plates in them are rarely whole bricks: 160 LDU is 6.67 bricks, but 20 plates. `decimals=1` writes 6.7.
- These grids count from the same origin as the coordinates: `-6` studs is x = -120, and 2 bricks up is y = -48. To count from a corner of the build, put that corner at x = 0 and z = 0.

## API

| Call | Does |
| --- | --- |
| `b.part(number, at, color=None, turn=0, up="up", matrix=None)` | Places a part. `color` is an LDraw name, such as `"light bluish grey"`, or a code. `turn` is degrees counterclockwise seen from above. `up` is where the studs face: `up`, `down`, `front`, `back`, `left`, `right`. `matrix` replaces both with 9 numbers as in LDraw files. |
| `b.model(file, at=(0, 0, 0), name=None, turn=0, up="up")` | Places a whole `.ldr` or `.mpd`, or the sub-model `name` in it. Returns its parts as a list. Use `Path(__file__).parent / "bench.ldr"` for files next to the script. |
| `b.View(plot, origin, scale, look="front", size=2.5)` | A view with the LDraw origin at the sheet point `origin`. `look`: `front`, `back`, `left`, `right`, `top`, `bottom`, `iso`, `iso-left`, or `(degrees above, degrees around)`. |
| `b.fit(plot, Frame(x, y, width, height), parts, look, scale=None)` | A view centered in an area of the sheet, at the largest usual scale that fits: 5:1, 2:1, 1:1, 1:2, 1:3, 1:4, 1:5, 1:10, 1:20, 1:50, 1:100 |
| `b.layout(plot, Frame(x, y, width, height), parts, looks=("front", "top"), gap=10, scale=None)` | A row of such views at one scale, as a list in the order of `looks` |
| `view.draw(parts, among=None, fill=False, studs=None)` | Draws parts without hidden lines, thick around and thin inside. `among`: everything that can hide them. `fill`: in their colors. Studs are left out when too small to read, unless set. |
| `view.section(parts, at, solid=None, uncut=(), spacing=1, studs=None)` | Cuts at an LDraw coordinate: y from the top (a floor plan), z from the front, x from a side. Hatches the cut and draws what lies beyond. `solid` hatches hollow bricks whole, as at small scales. Keep axles, pins, rods and pistons whole with `uncut`. |
| `view.stud_grid(parts, units="ldu")` | A pale grid with LDraw coordinates: a line per stud, and per brick or plate of height. `units="bricks"` or `"plates"` numbers it in studs across and in those up. Call it before drawing the parts. Its labels are on the left and below, so put dimensions above it or on its right. |
| `view.number(parts, build, y=None, x=None, balloons=False)` | Writes parts' item numbers in the list of `build` on the drawn parts. Kinds without room get a balloon on a rail at sheet `y` or `x`. With `balloons`, all kinds do. |
| `view.pitch_circle(center, teeth)` | A gear's pitch circle |
| `b.parts_list(plot, top_left, build, size=2.5, row=6)` | The table of parts to buy or pick: ITEM, QTY, PART, DESCRIPTION, COLOR |
| `b.check(plot, build)` | Adds hints to the warnings: plain bricks, plates and tiles that overlap or rest on nothing, and parts off the studs of the part below |
| `b.bounds(parts)` | The lowest and highest (x, y, z) without studs, to place dimensions |

- Parts are lists, so add them: `build = walls + roof`. Name the groups you will draw alone, such as courses.
- Points on views are `(x, y, z)`, or the two coordinates a straight view shows: `(x, y)` from the front or back, `(z, y)` from a side, `(x, z)` from the top or bottom. Isometric views take 3D points and no dimensions.
- `"left"` is seen from the left, so the front is on the right of the view. LeoCAD names these two sides the other way around.
- A layer seen from the top is hidden by the layers above it. Give `among` only what is built so far.

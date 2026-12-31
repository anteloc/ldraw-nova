# Parts, scales and recipes

## Choose the scale

Like other plans, a build is drawn to scale, not at its real size. Proportions stay right, dimensions give the size of the build, and `view.title` writes the scale.

| Build | On A3 | Shows |
| --- | --- | --- |
| Mechanism, up to 200 LDU | 2:1 | Teeth, pins, holes |
| One part or a small sub-model | 2:1 to 5:1 | Every edge |
| Small model, up to 300 LDU | 1:1 | Studs, hollow walls in sections |
| House on a 32 x 32 baseplate (640 LDU) | 1:2 | Joints, studs, item numbers |
| Large building or several baseplates | 1:4 or 1:5 | Outlines, courses, openings |

- On paper, `LDU x 0.4 x scale` is the size in mm: 640 LDU at 1:2 is 128 mm.
- Give views that line up one scale (`scale=front.scale`). First-angle layout: the plan below the front with the same origin x, the left side to its right with the same origin y.
- Use a larger scale for details and a smaller one for the isometric view. Studs show from 1:2 in elevations and 1:5 in plans.
- Item numbers need about 2.6 mm: a 1-wide brick has room at 1:2 with `studs=False`.
- When a sheet gets crowded, make a second script and sheet: for example, one for elevations and one for layers.

## Common parts

Reach is from the part's origin, in LDU. Lengths run along x unless noted. Find others with `x2cad parts`.

| Parts | Numbers | Reach |
| --- | --- | --- |
| Bricks 1 x 1, 2, 3, 4, 6, 8 | 3005, 3004, 3622, 3010, 3009, 3008 | y 0 to 24, z -10 to 10 |
| Bricks 2 x 2, 3, 4, 6, 8 | 3003, 3002, 3001, 2456, 3007 | y 0 to 24, z -20 to 20 |
| Plates 1 x 1, 2, 3, 4, 6, 8 | 3024, 3023, 3623, 3710, 3666, 3460 | y 0 to 8, z -10 to 10 |
| Plates 2 x 2, 3, 4, 6, 8 | 3022, 3021, 3020, 3795, 3034 | y 0 to 8, z -20 to 20 |
| Plates 4 x 4, 4 x 6, 4 x 8, 6 x 8 | 3031, 3032, 3035, 3036 | y 0 to 8, the longer side along x |
| Tiles 1 x 1, 1 x 2, 1 x 4, 2 x 2, 2 x 4 | 3070b, 3069b, 2431, 3068b, 87079 | y 0 to 8 |
| Baseplate 32 x 32 | 3811 | y 0 to 4 |
| Slopes 45 2 x 1, 2 x 2, 2 x 4 | 3040b, 3039, 3037 | z -30 to 10, facing the front |
| Ridge 45 2 x 4 | 3041 | z -20 to 20 |
| Round bricks 1 x 1, 2 x 2 | 3062b, 3941 | y 0 to 24 |
| Brick 1 x 1 with a stud on one side | 87087 | y 0 to 24 |
| Door frame 1 x 4 x 6 and its door | 60596; 60623 at (-32, 0, 5) from the frame | y 0 to 144 |
| Window frame 1 x 4 x 3 and its glass | 60594; 60603 at (0, 8, 4) from the frame | y 0 to 72 |
| Technic bricks 1 x 2, 4, 6, 8 | 3700, 3701, 3894, 3702 | Holes along z, at y 10, x every 20 between studs |
| Technic beams 3, 5, 7, 9, 11, 13, 15 | 32523, 32316, 32524, 40490, 32525, 41239, 32278 | Along **z**, holes along y through the origin's height |
| Axles 2, 3, 4, 5, 6, 8, 10, 12 | 3704, 4519, 3705, 32073, 3706, 3707, 3737, 3708 | Along x, centered |
| Pins, 2 and 3 long | 2780, 6558 | Along x, centered |
| Bush | 3713 | Along z, z -10 to 10 |
| Gears 8, 24, 40 teeth | 3647, 3648b, 3649 | Axle along z, z -10 to 10 |
| Engine cylinder, piston, rod, crank end, crank center | 2850b, 2851, 2852, 2853a, 2854 | See the piston engine example |

- Turn a part by 90 to point its length from x to z. For a beam with its holes along z, use `up="front"`, which stands it upright; with `turn=90` as well, it lies along x.
- To spin gears or axles about z, give a matrix: `(c, -s, 0, s, c, 0, 0, 0, 1)` with the cosine and sine of the angle.

## LEGO design basics

For the first draft, so that it looks like real LEGO. It is not a checklist to fix the build by.

- **Joints:** stagger them, so no joint sits right above another. Let walls pass each other at corners, in turn on each course.
- **Openings:** a door frame is 6 bricks high and a window 2 or 3. Put a brick across the top that rests on both sides.
- **Floors and roofs:** tie walls together with a layer of plates. Each row of 45 degree slopes stands one stud (20) further in than the row below, and one brick (24) up.
- **Scale of rooms:** a minifigure is about 4 bricks high, a door 6 bricks, a storey 7 to 10 bricks, and a street-side building 16 or 32 studs wide.
- **Sideways building:** 5 plates = 2 studs = 40 LDU, so parts turned with `up="front"` line up again every 40.
- **Technic:** holes are 20 apart. A Technic brick's hole is 10 below its top, so stacked bricks line up with beams only with two plates between them (24 + 16 = 40).
- **Gears** mesh when their centers are 1.25 x (teeth + teeth) apart: 8 and 24 teeth at 40, 8 and 40 at 60, 24 and 24 at 60. Turn one of them so that a tooth meets a gap, such as an 8-tooth gear by 22.5 degrees. The ratio is the teeth of the driven gear over the driver's.
- **Shafts** need two supports, and a bush or a gear on each side so they cannot slide out.

## Recipes

- **Facade or elevation:** `stud_grid`, `draw(build, fill=True)`, then the total width and the heights of floors as dimensions. Keep dimensions off the filled parts. An opening with a wall of the same color behind it looks closed, so draw the front wall alone: `draw(front_wall, fill=True)`.
- **Floor plan:** `section(build, y, studs=False)` from the top. Choose y in the middle of a course at window height, never at a joint: for example -84 cuts the fourth course.
- **Building plan, layer by layer:** one view per course from the top: `draw(layer, among=layer + below, fill=True, studs=False)`, then `number(layer, build)`.
- **Mechanism:** front view, a `section` along the main shaft with moving parts `uncut`, the plane marked with `cutting_plane` on the front view, gears alone with `pitch_circle` and the distance between centers, and an isometric view.
- **One part or sub-model as a schematic:** front, top, left and isometric views of `b.part(...)` or `b.model(...)` at 2:1, with its outside dimensions from `b.bounds`.
- **Every sheet:** the title block with `("UNITS", "DIMENSIONS IN LDU")`, or `"LDU UNLESS STATED"` with other units, the parts list, `b.check`, and a credit to the LDraw Parts Library (CC BY 4.0).

## Inspect and fix

Start each view, layer and set of dimensions with `plot.comment("Text", id="...")`. The id names it in warnings and lets you fix one part at a time.

1. Draw, and fix the warnings about the sheet. Those of `b.check` (`overlaps`, `rests on nothing`, `is off the studs of`) are only hints about the build: fix the obvious and easy ones once, and leave the rest.
2. Look at the PNG, or render one section with `x2cad sections render name.hgl -s facade -o facade.png`. Check that:
   - it looks like what was asked, with sensible proportions, doors at floor level, and nothing visibly floating or upside down;
   - every view shows the same build, and views that should line up do;
   - numbers, labels and dimensions are readable and point to the right part.
3. Make fixes in the design, not in the views: each view follows. Draw again, and read the list of changed sections. If a section changed that should not have, look at it.
4. If the user wants an image, see Deliver a PNG image in `x2cad-dsl`.

To have a sub-agent inspect a drawing, give it this brief with the paths filled in:

> Inspect the LEGO schematic `out/name/name.png`, and `name-grid.png` for sheet positions in mm. It should show: (what was asked). Units are LDU unless stated: stud 20, brick 24, plate 8, up is negative y. Its sections are listed by `uv run x2cad sections list out/name/name.hgl`; render one larger with `uv run x2cad sections render out/name/name.hgl -s ID -o out/name/ID.png`. Look for what makes it a bad drawing: wrong proportions, parts that visibly float or face the wrong way, views that disagree, and labels that are missing, wrong or hard to read. Do not check if the build is stable or can be built. Do not change any file. Reply with one line per problem: section id, sheet position (x, y), what is wrong, and how to fix it in LDU. Reply "no problems" if there are none.

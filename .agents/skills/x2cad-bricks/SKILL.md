---
name: x2cad-bricks
description: Draw LEGO and Technic builds from real LDraw parts, as elevations, floor plans, sections, building steps, gear trains and parts lists. Use for a LEGO plan, blueprint or schematic, or to draw an LDraw part, .ldr or .mpd file. For a picture that only looks like LEGO, use x2cad-dsl.
---

# Draw a LEGO schematic

Place real parts once, then draw every view from that one build, so that all views agree. **A clear, good-looking schematic soon beats a perfect build:** fix only the geometry and stability problems that are obvious and easy, and write no LDraw files unless asked.

If the user wants something "as if it were built from LEGO", they want a picture in that style, without real parts or a parts list: use `x2cad-dsl`. The `draw` loop and its warnings are there too.

## Start from a template

```sh
uv run x2cad init tower --template bricks
uv run x2cad draw out/tower/tower.py --draft
uv run x2cad parts brick 2 x 4   # Find parts: number, name, size, reach
```

Choose `bricks` for front and top views with a parts list, `steps` for a view per building step, or `mechanism` for gears. To change a drawing that exists, edit its script instead. This needs the `bricks` extra and the LDraw parts library: if either is missing, see Set up in `x2cad-dsl`.

## Place and draw

```python
from x2cad import Plot, bricks as b, drafting as d
from x2cad.geometry import Frame

course_1 = [b.part("3001", (x, -24, 0), "red") for x in (-40, 40)]
course_2 = [b.part("3001", (0, -48, 0), "yellow")]
build = course_1 + course_2

plot = Plot(420, 210)
d.pens(plot)
for name, view in zip(("Front", "Top"), b.layout(plot, Frame(20, 60, 380, 130), build)):
    plot.comment(name)
    view.draw(build, fill=True)
plot.comment("Parts list", id="parts")
b.parts_list(plot, (20, 45), build)
b.check(plot, build)
```

- **The build is in LDU**, LDraw's unit: a stud is 20 wide, a brick 24 high and a plate 8.
- **Y points down:** X goes right, Y **down** and Z back. With the ground at y = 0, the first course of bricks is at y = -24 and the second at -48.
- **A part's position** is usually the center of its top face, without studs. `x2cad parts` prints its reach from there.
- **The sheet is in millimeters:** frames, dimension offsets and text sizes.
- **Group parts** by course or function, such as `walls` and `roof`, to draw, number or fix each group alone.

Open [build methods](references/build.md) for sections, layers, grids, item numbers, imported models and dimensions in studs. Open [parts and recipes](references/parts.md) for common part numbers, scales, gear spacing, and how to lay out a facade, floor plan, building plan or mechanism. Two complete scripts are in `examples/`: `brick-townhouse.py` and `piston-engine.py`.

## Finish

Draw the main views before item numbers and small details. Look at the draft and check that:

- it looks like what was asked, with sensible proportions;
- nothing visibly floats, overlaps or faces the wrong way, and doors stand on the floor;
- numbers, dimensions and the parts list are complete and readable. On a crowded view, use `studs=False`.

The warnings of `b.check`, such as `rests on nothing`, are only hints: fix the obvious ones once, in the build and not in a view. After two failed fixes, simplify that detail.

Then run `uv run x2cad draw out/tower/tower.py --final` and look at the PNG. Tell the user in a line or two what is left to solve, such as a weak joint or a gear that you did not check.

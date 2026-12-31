---
name: x2cad-drafting
description: Make technical and engineering drawings with ISO sheets, title blocks, scaled views, dimensions, leaders, balloons, sections and parts lists. Use for machine parts, assemblies, blueprints, general arrangements, any drawing with dimensions, or 2D views of a build123d 3D model.
---

# Engineering sheets

For buildings use `x2cad-architecture`, for LEGO `x2cad-bricks`. If the subject is in a photo, begin with Schematics from photos in `x2cad-photo`. The `draw` loop and its warnings are in `x2cad-dsl`.

## Start with one view

```sh
uv run x2cad init plate --template component
uv run x2cad draw out/plate/plate.py --draft
```

Choose the template `assembly` for a build123d model, which needs the `cad` extra. To change a drawing that exists, edit its script instead.

1. **List what you know:** the sizes given, the views needed to show them, and what you must assume. Ask only if a missing size changes the design.
2. **Choose the page and scale**, with room around each view for its dimensions.
3. **Draw the outline and datum lines** of every view, then details, then dimensions. Take all views from the same named sizes, so that they agree.

```python
from x2cad import drafting as d

WIDTH, HEIGHT, HOLE = 80, 40, 8
plot, area = d.SheetSet("COVER", ("Front",), scale=2).new(1)
v = d.fit(plot, area, (0, 0, WIDTH, HEIGHT), scale=2)
plot.comment("Front: outline", id="front-outline")
plot.rect(v(0, 0), (v.length(WIDTH), v.length(HEIGHT)))
plot.comment("Front: holes", id="front-holes")
for center in d.array((15, 20), 2, 1, (50, 0)):
    plot.pen(v.thick)
    plot.circle(v(center), v.length(HOLE / 2))
    v.center_mark(center, HOLE / 2)
plot.comment("Front: dimensions", id="front-dimensions")
v.linear((0, 0), (WIDTH, 0), -12)
v.linear((0, 0), (0, HEIGHT), 12)
v.leader((15, 24), (150, 215), f"2 X Ø{HOLE}")
```

- **Model or sheet millimeters:** points and part sizes are model millimeters, and `v(x, y)` and `v.length()` turn them into the sheet's for `Plot` calls. Dimension offsets, leader text positions and text sizes are always sheet millimeters.
- **Scales** are fractions: `1/20` for 1:20, and `2` for 2:1. The title block prints the scale of `SheetSet`, so give `d.fit` the same one.
- **Pens:** dimensions and center marks leave the thin pen selected. Call `plot.pen(v.thick)` before the next outline.
- **Several views:** `d.cells(area, columns, rows)` splits the sheet. Keep the default first-angle layout: the top view goes below the front view, and the view from the left goes on its right.

Open [drafting methods](references/drawing.md) for every dimension, callout, symbol and table, and for ISO practice. Open [CAD projections](references/cad.md) only to draw views or hatched sections of a 3D model.

## Verify and deliver

Look at the draft and check that:

- every size that was asked for is there once, and is right;
- features line up from view to view, and the scale and units in the title block are true;
- no dimension, leader or note runs into another one.

If the same collision comes back after two fixes, change the layout or use a larger sheet. Leave the views that are right alone.

Then run `uv run x2cad draw out/plate/plate.py --final` and look at the PNG. Tell the user what you assumed. Put estimated sizes in parentheses, with `text="({})"`.

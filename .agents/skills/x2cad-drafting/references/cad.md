# Views from 3D models

Model the part as a solid with [build123d](https://build123d.readthedocs.io), then draw any view of it on a drafting `View`. The OpenCascade kernel removes hidden lines. This needs the `cad` extra: see Set up in `x2cad-dsl`.

```python
from build123d import Align, Box, Cylinder, Plane, Polygon, Pos, Rot, extrude
from x2cad import Plot, cad
from x2cad import drafting as d

plot = Plot(420, 297)
d.pens(plot)
MIN = (Align.CENTER, Align.CENTER, Align.MIN)  # Centered in X and Y, standing on Z = 0.
part = Box(120, 80, 12, align=MIN)  # Sizes along X, Y, Z.
part += Pos(0, 29, 60) * Rot(90, 0, 0) * Cylinder(25, 22)  # A boss along Y.
part += extrude(Plane.YZ.offset(10) * Polygon((28, 12), (28, 62), (-20, 12), align=None), amount=8)  # A rib
part -= Pos(0, 29, 60) * Rot(90, 0, 0) * Cylinder(15, 40)  # Subtract to make holes.

front, side = d.View(plot, (95, 170), 1), d.View(plot, (240, 170), 1)  # First-angle layout
cad.view(front, part, "front")  # Visible edges thick, hidden edges thin and dashed.
cad.section(side, [part], "left", 0)  # Cut at X = 0, looking from the left.
front.linear(cad.project((-60, 0, 0), "front"), cad.project((60, 0, 0), "front"), -12, axis="x")
```

- Models use X to the right, Y to the back and Z up, in millimeters.
- `look` is `"front"`, `"rear"`, `"top"`, `"bottom"`, `"left"` (seen from the left) or `"right"`. It can also be a pair `(direction, up)` for a pictorial view, such as `((1, 1, -1), (0, 0, 1))` for an isometric view from the front, left and above. Draw pictorial views without hidden lines (`hidden=False`), usually at a smaller scale.
- `cad.project(point, look)` gives a model point's view coordinates (right, up). Pass those to the View's dimensions, center lines and balloons, so they measure the model exactly.
- `cad.view(view, shapes, look, hidden=True)` draws a shape or an assembly given as a list. In an assembly, parts hide each other.
- `cad.section(view, parts, look, at, spacing=1.5, hidden=False)` cuts at the plane `at` model mm along the view direction and draws what lies beyond it.
  - It hatches each part's cut faces at 45°, −45°, 30° and so on, in turn.
  - Give `(part, angle)` to choose an angle, and `(part, None)` to leave a part unhatched, as for shafts, keys, pins and ribs cut along their length.
  - Mark the plane on another view with `view.cutting_plane`.
- Lines and circles come out as native HP-GL/2 lines, circles and arcs. Other curves come out as fine polylines.
- **First-angle layout:**
  - Place each view's `View` origin so that the views line up: the top view directly below the front view with the same origin x, and the view from the left directly right of the front view with the same origin y.
  - Keep about 30 mm between views for dimensions.
- **Robust models:**
  - Build one side of a symmetric part and `mirror` it, rather than building both sides. Mirrored parts are exact, and it avoids boolean failures that one side alone can hit.
  - Compare part volumes to catch a failed boolean, which shows up as a volume much too small, negative, or different from its mirror.
  - Prefer shapes without tangent edges where only the silhouette should show, such as an elliptical tire section instead of a rounded rectangle. Tangent edges draw as full lines.

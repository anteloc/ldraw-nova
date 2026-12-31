# Plot methods

## Coordinates

- Millimeters. The origin is at the **bottom left** and **Y points up**, as in HPGL, unlike SVG or screen coordinates.
- Points are `(x, y)` tuples. Angles are degrees, counterclockwise from the +X axis.
- The plotter grid is 0.025 mm (40 units per mm). Coordinates are rounded to it.

## API

```python
from x2cad import Plot

plot = Plot(width, height)   # page size in mm; pen 1 (black, 0.35 mm) is selected
```

| Call | Draws | HPGL |
| --- | --- | --- |
| `plot.comment("Orange sun with rays", id="sun")` | Nothing. Starts a section: labels the commands that follow on its own line of the `.hgl` file. Printable ASCII without double quotes. `id` (optional) names the section stably, as `{#sun}` at the end of the comment. | `CO` |
| `plot.pen(n, color=None, width=None)` | Selects pen `n` (1–255) and sets its color (CSS name, `"#rrggbb"` or `(r, g, b)`) and width in mm for this pen from now on. Pens 1–7 default to black, red, green, yellow, blue, magenta, cyan at 0.35 mm. | `PC` `PW` `SP` |
| `plot.line(p1, p2, ...)` | Open polyline | `PU` `PD` |
| `plot.polygon([p1, p2, p3, ...], holes=[[...], ...], fill=False, outline=True)` | Closed polygon, with any holes left unfilled | `PM` `FP` `EP` |
| `plot.rect(corner, (w, h), fill=False, outline=True)` | Rectangle. Negative `w` or `h` extends left or down. | `RR` `ER` |
| `plot.circle(center, r, fill=False, outline=True)` | Circle | `CI` |
| `plot.arc(center, r, start, sweep)` | Arc from angle `start` through `sweep` degrees (negative is clockwise) | `AA` |
| `plot.wedge(center, r, start, sweep, fill=False, outline=True)` | Pie slice | `WG` `EW` |
| `plot.bezier(start, c1, c2, end, ...)` | Cubic Bézier curves. Add three more points per extra curve. | `BZ` |
| `plot.spline([p1, p2, ...], closed=False, fill=False, outline=True)` | Smooth curve through every point, one native Bézier per span (centripetal Catmull-Rom, so no overshoot or loops). Repeat a point to make a sharp corner there. Only a closed spline can be filled. | `BZ`, with `PM` `FP` `EP` when closed |
| `plot.text(at, "TEXT", size=3.5, anchor="bottom-left", angle=0)` | Label in printable ASCII plus HP Roman-8 symbols such as Ø ± ° µ ½ (not ² ³ ×). `size` is the character height in mm. Each character advances 0.7 × size. | `SI` `LO` `DI` `LB` |
| `plot.fill_style("solid" \| "hatch" \| "crosshatch", spacing=1, angle=0)` | Fill style for later `fill=True` shapes. Hatching uses parallel pen lines `spacing` mm apart. | `FT` |
| `plot.line_type("solid" \| "hidden" \| "center" \| "phantom" \| "dotted", scale=1)` | Line type for later lines, outlines and hatch lines (not text), in ISO 128-2 proportions of the drawing pen's width: hidden 12 dash, 3 gap; center 24, 3, ½ dot, 3; phantom 24, 3, ½, 3, ½, 3; dotted ½, 3. `scale` lengthens the pattern. Every shape starts on a whole dash. | `UL` once, then `LT` per shape |

- `anchor` is the point of the text placed at `at`: `bottom-left`, `left`, `top-left`, `bottom`, `center`, `top`, `bottom-right`, `right` or `top-right`.
- A filled shape is painted in the current pen's color. Pass `outline=False` to drop its edge.
- Later shapes are drawn over earlier ones. Nothing is hidden: a plotter draws every line and fill.
- Use the line types as drafting standards do: `hidden` for edges behind other parts, `center` for axes and centers of circles, `phantom` for adjacent parts and alternative positions. Draw them with a thin pen, and call `plot.line_type()` to return to solid lines.
- `plot.hpgl()` returns the validated program as bytes, and `plot.summary()` returns the summary text. Use them in Python code or tests.

## Example

```python
import math
from x2cad import Plot

plot = Plot(60, 45)
plot.comment("Frame")
plot.rect((5, 5), (50, 30))
plot.comment("Orange hatched sun with eight rays", id="sun")
plot.pen(2, color="orange", width=0.5)
plot.fill_style("hatch", spacing=0.8, angle=45)
plot.circle((30, 20), 8, fill=True)
for i in range(8):
    a = math.radians(i * 45)
    plot.line((30 + 10 * math.cos(a), 20 + 10 * math.sin(a)),
              (30 + 13 * math.cos(a), 20 + 13 * math.sin(a)))
plot.comment("Caption")
plot.pen(1)
plot.text((30, 38), "SUN", size=3, anchor="bottom")  # Above the frame
```

Drawings to follow, if the project has any, are in `examples/<name>/` folders. Never take the contents of `out/` or `gallery/` as examples to follow.

## Tips

- Draw only what was asked. "A car" is the car alone on a white page: no person, ground, shadow or background, unless the request names them.
- Start each part of the picture with `plot.comment(...)` saying what it is. The `.hgl` file then reads as named sections that the `sections` commands can list, render and compare.
- Use Python for structure: functions for repeated parts (`def tree(x, y, size): ...`), loops for rows and rings, `math` for angles and slopes.
- Work out shared points with code, for example where a chimney meets a roof slope, instead of guessing. Then check them on the grid preview.
- For a physical pen plotter, prefer `fill_style("hatch")` to solid fills, and keep the spacing at or above the pen width.
- For the exact syntax and semantics of the HP-GL/2 commands, x2cad has a separate reference skill, `hpgl2`, which the user can add.

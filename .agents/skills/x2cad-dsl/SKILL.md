---
name: x2cad-dsl
description: 'Draw pictures as HP-GL/2 plotter files or PNG images by writing Python with the x2cad Plot DSL, then render, inspect and fix them in a loop. Use when asked to draw, plot, sketch or illustrate something as HPGL, HP-GL/2, a PNG image or for a pen plotter, or to change a drawing script that assigns a Plot to `plot`. Covers the draw command, millimeter coordinates (origin bottom left, Y up), every Plot method and the HPGL it emits, the summary warnings, the grid preview, PNG images of any size or scale with to-img, and fixing one named section at a time with stable ids (sections list, show, render, extract, replace, diff).'
---

# Draw HP-GL/2 with Python

Write a Python script that builds a `Plot`. The `draw` command runs it, writes the HP-GL/2 program and renders two PNGs for you to inspect. Each `Plot` call emits one to three native HP-GL/2 commands, so the `.hgl` file is a readable trace of your code.

For engineering drawings with sheets, dimensions, sections and parts lists, use the [x2cad-drafting skill](../x2cad-drafting/SKILL.md). For LEGO builds, use the [x2cad-bricks skill](../x2cad-bricks/SKILL.md). To trace something in a photo, or to make a schematic from photos, use the [x2cad-photo skill](../x2cad-photo/SKILL.md). All of them build on this `Plot`. If `uv run x2cad` is not found, see [Set up](#set-up).

## The loop

1. Write `out/name/name.py`, in a folder of its own under `out/`, which git should ignore. It must assign the drawing to a module-level variable named `plot`. `draw` writes the `.hgl` and both PNGs next to the script, so the folder holds the drawing and all its artifacts. If two drawings share something, such as the outline of a car, put it in a module next to the scripts, such as `car.py`, and import it with `from car import ...`.
2. Run it from the project's root:
   ```sh
   uv run x2cad draw out/name/name.py   # options: -o name.hgl, --dpi 150, --grid-mm 10
   ```
3. Read the summary on stdout, then view both images with your image reader:
   - `name.png`: the page as plotted.
   - `name-grid.png`: the same page over a millimeter grid. Lines are every 10 mm and every fifth line is darker. The axes are labeled in page millimeters with Y up, so you can read off coordinates for fixes.
4. Compare the image with what was asked. Fix the script and run it again until the drawing is right. On a redraw, `draw` also lists the sections the fix changed (see [Fix one part at a time](#fix-one-part-at-a-time)).

A Python error, including an invalid `Plot` argument, prints a traceback that names your script's line. No files are written in that case.

Summary example:
```text
wrote name.hgl
127 commands, 1092 bytes
page 120 × 80 mm; ink x 4.8–116.2, y 3.4–75.2 mm
WARNING: ink extends 6.2 mm past the right edge
```
A `WARNING` about ink past an edge means the renderer clips the ink outside the page. Move or shrink the shapes. Ink bounds include half of each pen width, so a line exactly on the page edge also warns.

The summary also checks the drawing the way a reviewer would, and each warning names the sections involved by their ids, with a sheet position to look at on the grid preview:

```text
WARNING: text "M20" in detail-dims is crossed by lines of detail at x 114.2, y 95.0 mm
WARNING: text "40" in frame-numbers overlaps "39" in frame-numbers at x 255.7, y 140.8 mm
WARNING: leaders cross in front-balloons at x 50.0, y 45.0 mm
WARNING: text "744" in side-dims is hard to read on the color under it at x 30.0, y 20.0 mm
WARNING: 28 texts in data-table are below 1.8 mm high (smallest 1.5 mm)
```

| Warning | Fix |
| --- | --- |
| Text crossed by lines | Move the text, or the line, such as a center line or hatching, so no line runs through it. With the drafting module, offset the dimension or set `at=`. |
| Text overlaps text | Move one of them, or make them smaller. |
| Leaders or dimension lines cross | Reorder the balloons or targets, or move a dimension further out. |
| Text hard to read on the color under it | Move the text to white paper, or give it a pen of a contrasting color. |
| Text below 1.8 mm | Make it 1.8 mm or larger, the smallest lettering that ISO 3098 allows on A4 and A3. |

Fix the warnings that matter, then draw again. Dimension text above its own dimension line, numbers inside their balloons, and table text inside its cells do not warn. After 20 warnings, the rest are only counted.

## Deliver a PNG image

The PNGs of `draw` are 150 DPI previews for you to inspect. When the user wants an image, finish the drawing, then convert its `.hgl`:

```sh
uv run x2cad to-img out/name/name.hgl -o out/name/name.png --page-size-mm 120 80
```

Give `--page-size-mm` the size of the `Plot`, which the summary prints, to keep the margins. Without it, the image is cropped to the ink. This replaces the preview `name.png`, and the next `draw` replaces it back, so convert again after a fix.

| Option | Image size |
| --- | --- |
| None | The longer side is 3000 pixels, whatever the size of the drawing |
| `--width-px 1600` or `--height-px 900` | That side in pixels. The other follows. |
| `--width-px 1920 --height-px 1080` | Exactly that, with the drawing centered on white |
| `--scale 1:50 --dpi 300` | For printing at that scale. `--scale 1:1` is true size. |

- View the image before you deliver it. If small text is hard to read, make the image larger. Text needs about 10 pixels of height: on a 420 mm wide sheet, 1.8 mm text gets 13 at the default size, but only 5 at `--width-px 1200`.
- `to-img` also converts `.svg` and `.dxf` files. SVG needs the native Cairo library.

Then decide whether to keep the `.hgl` file:

- **Keep it** if the user mentioned HPGL, a plotter, CAD or later changes, if you edited it by hand, or if no script can draw it again. When in doubt, keep it.
- **Delete it**, with `name-grid.png`, if the user only wanted a picture. Keep the script, because `draw` rebuilds the rest from it.
- Never delete an `.hgl` file that you did not generate. Tell the user which files are left.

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
- Start each part of the picture with `plot.comment(...)` saying what it is. The `.hgl` file then reads as named sections that the `sections` commands below can list, render and compare.
- Use Python for structure: functions for repeated parts (`def tree(x, y, size): ...`), loops for rows and rings, `math` for angles and slopes.
- Work out shared points with code, for example where a chimney meets a roof slope, instead of guessing. Then check them on the grid preview.
- For a physical pen plotter, prefer `fill_style("hatch")` to solid fills, and keep the spacing at or above the pen width.
- For the exact syntax and semantics of the HP-GL/2 commands, x2cad has a separate reference skill, `hpgl2`, which the user can add.

## Fix one part at a time

Each `plot.comment(...)` starts a section, which runs to the next comment. Every section has an id:

- `id="fe-lamps"` gives an explicit id, written as `{#fe-lamps}` at the end of the comment. It survives moves, edits and new titles. Use short ids such as `view-part` for the sections you will iterate on, and grep the script for the id to find a section's code.
- Without `id`, the id is a slug of the comment, as for Markdown headings: `Front elevation: lamps` becomes `front-elevation-lamps`. It survives moves and edits of the commands, but not a new title.
- Ids must be unique in a plot, so `plot.comment` raises an error on a repeated id or comment. Pass a distinct `id=`.

A selection `-s SECTION` is a section id, a 1-based index or part of a title, ignoring case, and can repeat. For example, `-s "Front elevation"` selects every section of that view.

```sh
uv run x2cad sections list name.hgl                    # id, line, bytes, pens and ink bounds of each section
uv run x2cad sections show name.hgl -s fe-lamps         # the section's HPGL
uv run x2cad sections render name.hgl -s fe-lamps -o lamps.png             # over the faded page
uv run x2cad sections render name.hgl -s fe-lamps --isolate --dpi 300 -o lamps.png  # alone, cropped
```

- **Find the part to fix.** Compare a region of the grid preview with the ink bounds in `sections list`. Then render the section to confirm that it is the one that draws there.
- **Check what a fix touched.** When `draw` overwrites an earlier `.hgl`, it prints the sections that differ. A status is one of these:
  - `changed`: the commands differ.
  - `added` or `removed`.
  - `moved`: the section is in a new place in the order.
  - `affected`: the commands are the same, but the section draws differently because it relies on a pen or fill style set by a changed section.

  If a section changed that you did not mean to change, undo that edit. To fix an `affected` section, select its pen and fill style at its start, so that it stands alone.

  ```text
  sections: 1 changed, 34 unchanged
    changed  fe-lamps  Front elevation: headlamps, indicators, bumper, windscreen, mirror
  ```
- **Edit the HPGL directly.** Do this for raw HPGL or for parallel work on separate parts:
  1. `sections extract FILE -s SECTION -o part.hgl` writes the selection with the state it needs. Every other section becomes a stub that draws nothing. Render it and fix it on its own.
  2. `sections replace FILE part.hgl [-o OUT]` puts back the sections you edited, matched by id. Stubs and unchanged sections are ignored.
  3. `sections diff OLD NEW` compares two files the same way `draw` does.

  For a file drawn from a script, fix the script instead, because `draw` overwrites the `.hgl`.
- **Pin the ids of a raw file.** `sections stamp FILE` writes every implicit id into its comment, so that the ids survive new titles.
- **Limit.** A section that starts with a relative move depends on where the previous section left the pen. `Plot` sections always start with an absolute move.

## Set up

**Never install anything on your own.** If something is missing, tell the user what it is, why the drawing needs it and how large it is, and let them install it or tell you to.

- **x2cad itself:** `uv run x2cad` is not found. The user finds the steps in the [README](https://github.com/anteloc/x2cad#install).
- **An extra:** x2cad stops with an error that has the command to add it. The other extras stay.
- **One of these skills:** they use each other, so the user should have all that start with `x2cad-`. The README has the command.

| Extra | Needed for | Size, about |
| --- | --- | --- |
| `preview` | The PNGs of `draw`, `sections render` and `to-img`, so for every drawing you inspect | 150 MB |
| `bricks` | The [x2cad-bricks skill](../x2cad-bricks/SKILL.md) | 50 MB |
| `photo` | The [x2cad-photo](../x2cad-photo/SKILL.md) and [x2cad-survey](../x2cad-survey/SKILL.md) skills | 1 GB to 6 GB, depending on the OS |
| `cad` | Views of 3D models in the [x2cad-drafting skill](../x2cad-drafting/SKILL.md) | 600 MB |

- x2cad isn't on PyPI, so a package with that name there could belong to someone else. Warn the user if they try it.
- In a checkout of x2cad itself, run `uv sync --all-extras` instead.

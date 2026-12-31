---
name: x2cad-dsl
description: Draw pictures, illustrations, patterns, diagrams and pen plots as HPGL, PNG, SVG or DXF, with a short Python script. Use when asked to draw, sketch, illustrate or plot something, to change an x2cad script or one part of an .hgl file, to fix the warnings of a drawing, or to set up x2cad.
---

# Draw with Python

All x2cad skills use the loop below. Start in the one that fits the task:

| Task | Skill |
| --- | --- |
| Illustration, pattern, diagram, or a picture of something in a LEGO-like style | This one |
| Parts, assemblies, and anything with dimensions or a title block | `x2cad-drafting` |
| Floor plans and buildings | `x2cad-architecture` |
| Builds from real LEGO parts | `x2cad-bricks` |
| Anything that starts from a photo | `x2cad-photo` |

## The loop

For new work choose the template `illustration`, `pattern` or `schematic`, and a new lowercase name with hyphens. To change a drawing that exists, edit its script and skip `init`.

```sh
uv run x2cad init hills --template illustration
uv run x2cad draw out/hills/hills.py --draft
```

1. **Adapt the starter.** Draw the complete silhouette first, then details. Draw only what was asked: no background, ground, shadow or people unless the request names them. Compute shared points once, loop over repeats, and start each part with `plot.comment("Title", id="part")`.
2. **Draw it** with the cheapest mode that answers your question:

   | `draw` with | Writes | Use it to |
   | --- | --- | --- |
   | `--check` | Nothing | Validate after changing numbers |
   | `--draft` | `.hgl` and a quick `.png` | Look at a change |
   | No option | `.hgl`, `.png` and `-grid.png` | Read positions in mm off the grid |
   | `--final` | `.hgl` and a 3000 pixel `.png` | Deliver |

3. **Read the summary, then look at the PNG** and compare it with the request. Every mode prints the [warnings](#warnings).
4. **Fix the script** and draw again. `draw` lists the sections that changed: undo a change that you did not intend. After two attempts without improvement, simplify that part or draw it another way. Stop when the drawing shows what was asked and its warnings are fixed or explained.

One `draw` command takes several scripts. `--json` prints all warnings, and `--timings` the slow stages. Scripts run as Python code, so draw only those you trust.

The script assigns a `Plot` to `plot`. Units are millimeters from the bottom left, with X right and **Y up**.

```python
from x2cad import Plot

plot = Plot(120, 80)
plot.comment("Dial", id="dial")
plot.pen(1, width=0.4)
plot.circle((60, 40), 30)
plot.line((60, 40), (75, 58))
```

Open [Plot methods](references/plot.md) for curves, fills, line types, text and tips. Do not copy earlier work from `out/` or `gallery/`.

## Warnings

A warning names the sections by id and gives a position in mm, as on the grid:

```text
WARNING: ink extends 6.2 mm past the right edge
WARNING: text "M20" in detail-dims is crossed by lines of detail at x 114.2, y 95.0 mm
```

| Warning | Fix |
| --- | --- |
| Ink past an edge | It is cut off there. Move or shrink the shapes, or enlarge the page. |
| Text crossed by lines | Move the text or the line. For a dimension, change its offset or `at=`. |
| Text overlaps text | Move one, or make both smaller |
| Leaders or dimension lines cross | Reorder the targets, or move a dimension further out |
| Text hard to read on the color under it | Move it to white paper, or use a pen of a contrasting color |
| Text below 1.8 mm | Make it 1.8 mm or larger, or use a larger page |

If a warning repeats, fix the rule that places those items, not each one.

## Fix one part at a time

Find the section's id in the script and edit that code. To look at it alone, enlarged:

```sh
uv run x2cad sections render out/hills/hills.hgl -s sun --isolate -o out/hills/sun.png
```

Open [sections](references/sections.md) to list or compare sections, or to edit an `.hgl` file that has no script.

## Deliver a PNG image

Run `draw --final` and look at the image. Open [image sizes](references/images.md) for exact pixels, a print resolution, a crop, or to decide which files to keep. For other formats, use `uv run x2cad to-svg` or `to-dxf` with `NAME.hgl -o OUTPUT`.

## Set up

If a command, an extra or the LDraw library is missing, open [setup](references/setup.md). Tell the user what is missing, and never install it yourself unless they say so.

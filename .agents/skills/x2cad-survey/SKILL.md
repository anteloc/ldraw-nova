---
name: x2cad-survey
description: Measure a car, machine, building or other real thing from two or more photos of it, and draw its side, front, rear and top views with real dimensions. Use after x2cad-photo has described and outlined the photos, when several views or a 3D position of each part is needed.
---

# Measure from several photos

**Begin with Schematics from photos in `x2cad-photo`.** Its steps 1 to 3 give you the sources, a thorough description and one outline script per photo. This skill does steps 4 and 5: it finds where every outline lies in space, and draws any view of them. For one photo, stay in `x2cad-photo`.

## Start from a template

```sh
uv run x2cad init frame --template survey
uv run x2cad draw out/frame/frame.py --draft
```

The template runs with three synthetic pictures of a box. Replace the pictures and all marks with your own, and import the outlines that you already have. It needs the `preview` and `photo` extras: if one is missing, see Set up in `x2cad-dsl`.

**Never work out positions in your head.** Write pixels in the script, run it and read the positions that it prints.

1. **Name the photos:** `Survey(folder, {"side": ("side.jpg", 0), "front": ("front.jpg", 45)})`. The number is roughly where the photographer stood, in degrees: 0 before the main side, 90 before its right end, -90 before its left. Positions are `(x, y, z)` in millimeters: x to the right, y towards the main side, z up.
2. **Find the cameras.** Mark 15 to 30 points that you can find exactly in two photos or more: at least 8 in each photo, spread over all of it. Give them to `solve`, with an `origin` and one true distance as `scale`. In each overlay, a cross is your pixel and a circle is where the point must be. Fix the points that warnings name **before you add any line**.
3. **Add the lines**, a few parts at a time:

   | The part | Use |
   | --- | --- |
   | A line or outline that two photos show | `line`, or `trace` with a box in each |
   | Seen in one photo only | `line` or `trace` with `on=[parts around it]`, or `x=`, `y=` or `z=` |
   | The outline of a rounded body against the background | `outline` |
   | Known positions, or a correction by hand | `put` |

4. **Check each part in all photos.** It is drawn over every one, also those where you did not mark it. If it lies right there too, its place in space is right.
5. **Draw the views** with `view(plot, look, origin, scale)`. What you draw first hides what you draw later, so begin with what lies on top.

Open [survey methods](references/survey.md) before you write your own script: it has a complete example, every argument, and a fix for each warning.

While you fix one part, `--check --timings` prints the numbers, and `--draft --photo side` writes only that overlay. The cameras are not solved again unless you change a point. After two failed corrections, put the part on a known surface with `on`, or draw it by hand and tell the user.

## Finish

A good drawing looks like the thing at once, not only when measured. Compare it with the photos area by area, both enlarged, and with the description part by part: lines end at another line or behind a part, curves run smoothly, nothing is missing, and the views agree.

Then run `uv run x2cad draw out/frame/frame.py --final`, look at the PNG, and export as in Deliver in `x2cad-photo`, with the scale of the drawing for a DXF of real size, such as `--scale 1:5`. Tell the user where the scale comes from, how exact the points are, and what is estimated or drawn by hand.

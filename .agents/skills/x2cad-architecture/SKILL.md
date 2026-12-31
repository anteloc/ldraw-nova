---
name: x2cad-architecture
description: Draw floor plans, room layouts, building sections, elevations and coordinated sheet sets, with walls, doors, windows, stairs and room areas. Use for a flat, house, office, museum or other building, on one floor or several.
---

# Draw a building

To measure a real building from photos, begin with Schematics from photos in `x2cad-photo`. For a LEGO building use `x2cad-bricks`. The `draw` loop and its warnings are in `x2cad-dsl`, and all dimensions, leaders and tables of `x2cad-drafting` work here too.

## Start from a template

Choose `plan` for one floor, or `building` for several floors with a section and elevations. To change a drawing that exists, edit its script instead.

```sh
uv run x2cad init museum --template building
uv run x2cad draw out/museum/*.py --check
uv run x2cad draw out/museum/museum.py --draft
```

`building` writes one small script per sheet. All of them take their geometry from `building_set/__init__.py`, so make every change there. To add or remove a sheet, change `titles`, the branches of `sheet()` and the small scripts together.

1. **Settle the brief:** the rooms, total area, number of floors and their heights, entrance, and which way is north. State what you assume, and ask only if it changes the design. Gross area counts walls, stairs and corridors, so the clear rooms add up to less.
2. **Set the footprint and scale.** Everything is in model millimeters. 1:50 suits a flat and 1:200 a large building. The starter is 50 x 40 m on three floors, 6000 m2 gross, at 1:200.
3. **Lay out each floor** in this order: exterior walls, stairs and lifts, structure, rooms, then doors and windows. Every room needs a door, and every floor a way up. Stairs, lifts and columns stay in the same place on all floors, so draw them with one function.
4. **Reuse the same numbers** for windows and levels in the plans, the elevations and the section.

## Geometry

```python
from x2cad import Plot
from x2cad import drafting as d
from x2cad.architecture import Building, Opening, Plan

model = Building(12000, 7500, (3000,))  # Width, depth, and the height of each floor
plot = Plot(210, 148)
d.pens(plot)
view = Plan(plot, (35, 30), 1/100)  # Where (0, 0) is on the sheet, and the scale
plot.comment("Exterior walls", id="exterior")
model.perimeter(view, south=[Opening(1500, 1000)], north=[Opening(3000, 3500, "window")])
plot.comment("Partition", id="partition")
view.wall((8000, 0), (8000, 7500), openings=[Opening(1500, 900, swing=-1)])
view.room("STUDIO", (100, 100), (7800, 7300))
```

| Call | Draws |
| --- | --- |
| `Opening(at, width, kind="door", swing=1)` | Used by walls. `at` runs from the start of the wall to the first jamb. `kind`: `door`, `double`, `window` or `gap`. |
| `model.perimeter(view, thickness=200, south=[...], north=[...], west=[...], east=[...])` | The four exterior walls. Offsets start at the left, or at the bottom for `west` and `east`. |
| `view.wall(a, b, thickness=200, openings=[...])` | One wall along its centerline |
| `view.room(name, corner, size, area=True)` | The name and area of a clear rectangle, inside the walls |
| `view.stairs(corner, size, steps, landing=0)` | A straight flight that rises along +Y |
| `view.columns(origin, columns, rows, pitch, width=400)` | A grid of square columns |
| `model.elevation(view, end=False, windows=[(offset, width)], sill=900, height=1600)` | A facade, with the same windows on every floor. `end=True` shows the side that `depth` measures. |
| `model.section(view, end=False, slab=250, wall=200)` | Exterior walls and floor slabs, cut. Add stairs, inner walls and openings yourself. |

- **Doors:** `swing=1` opens to the left, looking along the wall. In `perimeter` that is inwards on `south` and `east`, but **outwards on `north` and `west`**, so use `swing=-1` there to open inwards.
- **Width and depth** run between wall centerlines. The outside is one wall thickness larger.
- **`Building` is a rectangle.** For another shape, draw each exterior wall with `view.wall`.
- `model.levels` has the height of every floor and of the roof, from 0.

## Finish

Look at one floor plan before you repeat its layout on other floors. Then check every sheet:

- all rooms can be reached, and doors open to the right side and clear of each other;
- stairs are in the same place on every floor, and long enough for the floor height;
- windows and heights agree in plans, elevations and section;
- areas add up, and labels are readable and clear of lines.

If two fixes of one area fail, simplify it, and keep the sheets that are done. Then run `uv run x2cad draw out/museum/*.py --final` and look at every PNG. Tell the user what you assumed, and that this is a concept, not a drawing to build from.

# Building pieces

Finished windows, doors and trim for buildings at minifigure scale. Leave a hole in the wall and set the piece in it; no part numbers needed.

| Piece | Hole in the wall | Reaches out | Preview |
|---|---|---|---|
| `arched-window` | 6 studs x 7 bricks, 2 deep | 1 stud | ![arched window](arched-window.png) |
| `arched-window-flowers` | 6 studs x 7 bricks, 2 deep | 1 stud | ![arched window with a flower box](arched-window-flowers.png) |
| `arched-door` | 6 studs x 9 bricks, 2 deep | – | ![glazed double door](arched-door.png) |
| `shop-window` | 6 studs x 8 bricks, 2 deep | 3.6 studs | ![shop window with an awning](shop-window.png) |
| `entrance` | 8 studs x 9 bricks, 4 deep | – | ![recessed entrance](entrance.png) |
| `bay-window` | 10 studs x 9 bricks, 1 deep | 3 studs, and 1 brick below the hole | ![bay window with a balcony](bay-window.png) |
| `cornice` | 4 studs x 3 bricks, repeat it | 1 stud | ![cornice](cornice.png) |
| `cornice-end` | 8 studs x 3 bricks | 1 stud, also past the corner | ![cornice end](cornice-end.png) |
| `pediment` | none: stands on the cornice, 10 studs wide, 2 deep | – | ![round pediment](pediment.png) |

## Use a piece

```json
{
  "version": 1,
  "author": "Your name",
  "includes": ["../../examples/pieces/arched-window.plan.json"],
  "sections": [{
    "name": "house.ldr",
    "description": "A wall with an arched window",
    "steps": [[
      {"id": "wall", "ref": "wall.ldr", "colour": 320, "at": [0, 0, 0]},
      {"id": "window-left", "ref": "arched-window.ldr", "colour": 320, "at": [40, -288, 0]}
    ]]
  }]
}
```

- **Position:** the origin of a piece is the lower left front corner of its hole. With the wall face at Z = 0, a hole that starts x studs from the left and y bricks up is `"at": [20 * x, -24 * y, 0]`. The street is at -Z.
- **Colour:** give the placement the colour of the wall. The parts of the piece that belong to the wall take it; trim and glass keep their own colours.
- **Hold it:** the piece stands on the bricks below the hole. Run the course above the hole across its full width, over both edges: that course locks the piece in.
- **Balcony:** put `arched-door` on top of `bay-window`, 2 studs in from its left edge and 9 bricks up.
- **Cornice:** `cornice-end` at the left corner, `cornice` every 4 studs, then `cornice-end` with `"mirror": "x"` placed at the right edge of the wall. The wall is 16 studs wide or more, in steps of 4.
- **Floor:** `entrance` needs a floor that reaches 3 studs behind the wall face.

Maintainers: `scripts/building_pieces.py` writes the plans, models and previews; `tests/test_building_pieces.py` checks holes, clashes and colours. The designs come from the Linden Café front that scored 5 of 5 in a blind comparison on 2026-12-23, checked close up and again inside a second house.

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

The smallest plan that builds. Give the wall around the pieces its own techniques; [`fill`](../../docs/agent/reference/plans.md#fill-a-gap) is only for the gaps that remain, here the whole plain wall and the floor.

```json
{
  "version": 1,
  "author": "Your name",
  "includes": ["../../examples/pieces/arched-window.plan.json"],
  "sections": [{
    "name": "storey.ldr",
    "description": "A storey with two arched windows and a floor on top",
    "steps": [
      [{"id": "walls", "colour": 320, "at": [0, 0, 0], "fill": {
        "with": "bricks", "size": [20, 10, 12], "walls": 2,
        "holes": [{"at": [3, 1, 0], "size": [6, 7, 2]}, {"at": [11, 1, 0], "size": [6, 7, 2]}]}}],
      [{"id": "window-left", "ref": "arched-window.ldr", "colour": 320, "at": [60, -24, 0]},
       {"id": "window-right", "ref": "arched-window.ldr", "colour": 320, "at": [220, -24, 0]}],
      [{"id": "floor", "colour": 70, "at": [0, -240, 0], "fill": {"with": "plates", "size": [20, 2, 12]}}]
    ]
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

```ldraw-knowledge
[
 {
  "id": "piece-arched-window",
  "title": "Finished piece: Arched window",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:arched-window"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made arched window with a fanlight and a stone arch for a building wall at minifigure scale: include the plan and place arched-window.ldr; no part numbers needed. Needs a hole of 6 studs x 7 bricks, 2 studs deep.",
  "plan": "examples/pieces/arched-window.plan.json",
  "preview": "examples/pieces/arched-window.png",
  "subjects": [
   "arched window",
   "house front",
   "facade opening"
  ]
 },
 {
  "id": "piece-arched-window-flowers",
  "title": "Finished piece: Arched window with a flower box",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:arched-window-flowers"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made arched window with a flower box on its sill for a building wall at minifigure scale: include the plan and place arched-window-flowers.ldr; no part numbers needed. Needs a hole of 6 studs x 7 bricks, 2 studs deep.",
  "plan": "examples/pieces/arched-window-flowers.plan.json",
  "preview": "examples/pieces/arched-window-flowers.png",
  "subjects": [
   "arched window",
   "flower box",
   "window sill"
  ]
 },
 {
  "id": "piece-arched-door",
  "title": "Finished piece: Glazed double door under an arch",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:arched-door"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made glazed double door, also the balcony door on top of the bay window for a building wall at minifigure scale: include the plan and place arched-door.ldr; no part numbers needed. Needs a hole of 6 studs x 9 bricks, 2 studs deep.",
  "plan": "examples/pieces/arched-door.plan.json",
  "preview": "examples/pieces/arched-door.png",
  "subjects": [
   "glazed door",
   "balcony door",
   "french window"
  ]
 },
 {
  "id": "piece-shop-window",
  "title": "Finished piece: Shop window with an awning",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:shop-window"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made shop front window with a striped awning for a building wall at minifigure scale: include the plan and place shop-window.ldr; no part numbers needed. Needs a hole of 6 studs x 8 bricks, 2 studs deep; the awning reaches out 3.6 studs.",
  "plan": "examples/pieces/shop-window.plan.json",
  "preview": "examples/pieces/shop-window.png",
  "subjects": [
   "shop window",
   "shop front",
   "awning",
   "cafe front"
  ]
 },
 {
  "id": "piece-entrance",
  "title": "Finished piece: Recessed entrance",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:entrance"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made recessed street entrance with a door for a building wall at minifigure scale: include the plan and place entrance.ldr; no part numbers needed. Needs a hole of 8 studs x 9 bricks, 4 studs deep; the floor reaches 3 studs behind the wall face.",
  "plan": "examples/pieces/entrance.plan.json",
  "preview": "examples/pieces/entrance.png",
  "subjects": [
   "front door",
   "entrance",
   "doorway"
  ]
 },
 {
  "id": "piece-bay-window",
  "title": "Finished piece: Bay window with a balcony",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:bay-window"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made bay window, an oriel, with a balcony on top for a building wall at minifigure scale: include the plan and place bay-window.ldr; no part numbers needed. Needs a hole of 10 studs x 9 bricks, 1 stud deep; it reaches out 3 studs.",
  "plan": "examples/pieces/bay-window.plan.json",
  "preview": "examples/pieces/bay-window.png",
  "subjects": [
   "bay window",
   "oriel",
   "balcony",
   "railing"
  ]
 },
 {
  "id": "piece-cornice",
  "title": "Finished piece: Cornice",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:cornice"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made roof edge moulding that repeats every 4 studs along the wall top for a building wall at minifigure scale: include the plan and place cornice.ldr; no part numbers needed. Needs 4 studs x 3 bricks, repeated.",
  "plan": "examples/pieces/cornice.plan.json",
  "preview": "examples/pieces/cornice.png",
  "subjects": [
   "cornice",
   "roof edge",
   "eaves",
   "moulding"
  ]
 },
 {
  "id": "piece-cornice-end",
  "title": "Finished piece: Cornice end",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:cornice-end"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made left end of the cornice; mirror it for the right end for a building wall at minifigure scale: include the plan and place cornice-end.ldr; no part numbers needed. Needs 8 studs x 3 bricks, past the corner.",
  "plan": "examples/pieces/cornice-end.plan.json",
  "preview": "examples/pieces/cornice-end.png",
  "subjects": [
   "cornice",
   "roof edge",
   "corner"
  ]
 },
 {
  "id": "piece-pediment",
  "title": "Finished piece: Round pediment",
  "scope": "construction",
  "kind": "piece",
  "aliases": [
   "piece:pediment"
  ],
  "families": [
   "building"
  ],
  "lesson": "Ready-made round pediment that stands on the cornice above the middle of the front for a building wall at minifigure scale: include the plan and place pediment.ldr; no part numbers needed. Needs no hole: 10 studs wide, 2 deep, on the cornice.",
  "plan": "examples/pieces/pediment.plan.json",
  "preview": "examples/pieces/pediment.png",
  "subjects": [
   "pediment",
   "gable",
   "roof ornament"
  ]
 }
]
```

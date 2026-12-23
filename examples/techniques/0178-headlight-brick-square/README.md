# Make a 2 x 2 stud square from four headlight bricks

![Make a 2 x 2 stud square from four headlight bricks](image.png)

- **Need:** A small square with studs on four sides, or pinwheel tiles
- **How it works:** Four headlight bricks are each turned 90 degrees from the last, every side stud going into the next brick's underside. The 4 LDU by which a brick is taller than it is wide tucks into the neighbour's recess, giving an exact square with interlocking seams.
- **Numbers:** Square 40 x 40 LDU, 20 LDU thick. Bricks turned 0, 90, 180 and 270 degrees. The board tiles four squares into 80 x 80 LDU.
- **Key parts:** 4070 1x1 headlight brick; side stud, recess and extra height let four lock in a ring
- **Mount:** Each side of a square shows one stud and one square back opening, which takes a stud. Stack or line up squares that way; the two flat faces are smooth.
- **Adapt:** Tile in any number of rows and columns at a 40 LDU pitch. Recolour or rotate squares to make other patterns.

## Place it

```json
"assets": ["../../examples/techniques/0178-headlight-brick-square/model.mpd"]

{"id": "headlight-brick-square", "ref": "0178.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [0, -16, -130]}}
```

Its colours: 15 White, 0 Black, 14 Yellow, 4 Red. Add `"recolour": {"15": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0178.ldr` | result | Four pinwheel squares tiled two by two into a flat checkered panel. | `"under": {"stud_at": [0, -16, -130]}`; 2 studs fit a host |

Source: [brick.camp 0178](https://brick.camp/entry/headlight-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0178",
 "title": "Make a 2 x 2 stud square from four headlight bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A small square with studs on four sides, or pinwheel tiles. Four headlight bricks are each turned 90 degrees from the last, every side stud going into the next brick's underside. The 4 LDU by which a brick is taller than it is wide tucks into the neighbour's recess, giving an exact square with interlocking seams.",
 "aliases": ["technique:0178"],
 "families": ["technique", "directions"],
 "subjects": ["studs on all four sides", "pinwheel pattern", "checkered wall", "mosaic tile without printing", "headlight brick square", "four way snot block", "window lattice pattern", "wall texture tessellation"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["4070"],
 "section": "0178.ldr",
 "model": "examples/techniques/0178-headlight-brick-square/model.mpd",
 "model_sha256": "c30b02c5026197eb6368a41e0f3ef04c8cf81d3dfc685b5dc28dd1ad6dd50b3d",
 "parts_digest": "af77d731d28ecd67",
 "preview": "examples/techniques/0178-headlight-brick-square/image.png",
 "source": "https://brick.camp/entry/headlight-square/"
}]
```

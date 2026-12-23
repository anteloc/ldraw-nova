# Turn a plate off grid by swapping diagonals

![Turn a plate off grid by swapping diagonals](image.png)

- **Need:** Set a plate or wall at a small angle on the grid
- **How it works:** A rectangular plate is turned so that two of its opposite corner studs' positions land on the other diagonal of the same rectangle on the grid below. It is held only at those two corners, and the turn angle follows from the plate's width and length.
- **Numbers:** turn angle = 2 x atan((width-1)/(length-1)) in studs: 2x8 gives 16.3 degrees, 4x8 gives 46.4 degrees (the model draws the 4x8 at 45 and the 2x8 at 16); pivot studs are (length-1) x 20 by (width-1) x 20 LDU apart.
- **Key parts:** 3034 2x8 plate turned about 16 degrees; 3035 4x8 plate turned about 45 degrees; 6141 round 1x1 plate marking the two pivot corners
- **Mount:** Push the plate's two diagonal corner sockets onto two grid studs that sit at the opposite corners of its straight footprint. Studs face up (-Y); the rest of the plate stays free above the studs below.
- **Adapt:** Choose any width and length and use the formula; 2x3 gives 53.1 degrees and 2x16 gives 7.6. The pivot spacing must match the plate's own corner studs.
- **Care:** Model angles are rounded, so no joint is recorded; use the exact angle. Other grid studs under the turned plate must be left off or tiled.

## Place it

```json
"assets": ["../../examples/techniques/0111-switched-diagonal-plate/model.mpd"]

{"id": "switched-diagonal-plate", "ref": "0111 - switched-diagonal-4x8.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [30, 8, -20]}}
```

Its colours: 14 Yellow, 47 Trans_Clear, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0111 - switched-diagonal-4x8.ldr` | result | 4x8 plate turned across its clear straight footprint, pivots marked | `"on": {"socket_at": [30, 8, -20]}`; 32 undersides fit a host |
| `0111 - switched-diagonal-2x8.ldr` | variant | 2x8 plate turned across its clear straight footprint, pivots marked | `"on": {"socket_at": [30, 8, 100]}`; 16 undersides fit a host |
| `3811.dat` | aid | Baseplate shown as a background stud grid | a part: `part 3811` lists its studs and undersides |

Source: [brick.camp 0111](https://brick.camp/entry/plate-switch-diagonals/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0111",
 "title": "Turn a plate off grid by swapping diagonals",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Set a plate or wall at a small angle on the grid. A rectangular plate is turned so that two of its opposite corner studs' positions land on the other diagonal of the same rectangle on the grid below. It is held only at those two corners, and the turn angle follows from the plate's width and length.",
 "aliases": ["technique:0111"],
 "families": ["technique", "angles"],
 "subjects": ["angled wall on baseplate", "rotate a plate off the grid", "door set at an angle", "diagonal building without hinges", "small skew angle for a roof or wing", "16 degree turn", "45 degree angled house", "off grid placement with two studs"],
 "techniques": ["stud turn"],
 "key_parts": ["3034", "3035", "6141"],
 "section": "0111 - switched-diagonal-4x8.ldr",
 "model": "examples/techniques/0111-switched-diagonal-plate/model.mpd",
 "model_sha256": "7cb4e94679e9abc89057a13bc49a0850b8c8810a42f7f4410156340150680740",
 "parts_digest": "db500cbcaf1e359b",
 "preview": "examples/techniques/0111-switched-diagonal-plate/image.png",
 "source": "https://brick.camp/entry/plate-switch-diagonals/"
}]
```

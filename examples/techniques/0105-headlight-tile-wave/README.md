# Wavy checkered tile floor on headlight bricks

![Wavy checkered tile floor on headlight bricks](image.png)

- **Need:** A tiled surface with staggered, wavy rows of 1x1 tiles
- **How it works:** Headlight bricks lie on their backs in columns, each stud pushed into the next underside, so their front studs face up and each carries a 1x1 tile. Every other column starts one plate later, filled by a 1x1 plate at the ends, and a 1x8 plate across each end ties the columns together.
- **Numbers:** tile pitch 24 LDU along a column and 20 LDU across; alternate columns shifted 8 LDU; gaps of 4 LDU between tiles in a column; panel 8 columns of 8 bricks, 160 by 216 LDU, 24 LDU thick with tiles.
- **Key parts:** 4070 lies on its back; front stud holds a tile and top stud joins the next brick; 3070b tile face of the surface; 3024 8 LDU filler that sets the column shift; 3460 end plate tying all columns
- **Mount:** Tiles face up (-Y). The bricks run along Z; the end plates and brick backs can be joined into a frame or base. Column end studs face +Z.
- **Adapt:** Add columns in pairs and bricks along each column; keep the 8 LDU shift on every other column and lengthen the end plates to match.
- **Care:** The displayed panel leaves some tiles off one column and two bricks tipped out; fill them in for a finished surface.

## Place it

```json
"assets": ["../../examples/techniques/0105-headlight-tile-wave/model.mpd"]

{"id": "headlight-tile-wave", "ref": "0105 - headlight-tile-wave.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [60, -76.414, -112.414], "socket_axis": "-Z"}}
```

Its colours: 14 Yellow, 4 Red, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0105 - headlight-tile-wave.ldr` | result | Panel of checkered 1x1 tiles in shifted columns of headlight bricks | `"on": {"socket_at": [60, -76.414, -112.414], "socket_axis": "-Z"}`; 8 undersides fit a host |
| `0105 - loose-headlight-bricks.ldr` | aid | Two headlight bricks tipped out of a column to show the part | – |

Source: [brick.camp 0105](https://brick.camp/entry/headlight-tile-wave-pattern/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0105",
 "title": "Wavy checkered tile floor on headlight bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A tiled surface with staggered, wavy rows of 1x1 tiles. Headlight bricks lie on their backs in columns, each stud pushed into the next underside, so their front studs face up and each carries a 1x1 tile. Every other column starts one plate later, filled by a 1x1 plate at the ends, and a 1x8 plate across each end ties the columns together.",
 "aliases": ["technique:0105"],
 "families": ["technique", "surfaces"],
 "subjects": ["wavy tiled floor", "cobblestone surface with small tiles", "checkered pavement with offset rows", "woven or wave texture", "roof tile pattern", "street paving from 1x1 tiles", "SNOT floor with staggered squares"],
 "techniques": [],
 "key_parts": ["3024", "3070b", "3460", "4070"],
 "section": "0105 - headlight-tile-wave.ldr",
 "model": "examples/techniques/0105-headlight-tile-wave/model.mpd",
 "model_sha256": "c1667c5ff94187505060fecf639df5ed3cb4717e5f56045b25089d5b51894ebc",
 "parts_digest": "0fd33de015b971b2",
 "preview": "examples/techniques/0105-headlight-tile-wave/image.png",
 "source": "https://brick.camp/entry/headlight-tile-wave-pattern/"
}]
```

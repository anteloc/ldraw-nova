# Tilted square frame from interlocked brackets

![Tilted square frame from interlocked brackets](image.png)

- **Need:** I want a diagonal or rotated square ring using only orthogonal parts
- **How it works:** Each 44728 bracket's 8 LDU horizontal plate is held in the 8 LDU gap between the two stud rows on the next bracket's 2x2 flange. This gives a fixed staircase step of 3 plates by 2 plates. At each corner the bracket turns 90 deg, so four equal staircases close into a square tilted against the grid.
- **Numbers:** Step per bracket: 24 LDU along the side and 16 LDU across. Sides run at about 33.7 deg (atan 2/3) to the grid. 4 sides. Studs tilted 90 and 180 deg. Depth 2 studs (40 LDU). The model uses 16 brackets per frame (4 per side), origins spanning about 172 x 172 LDU. About 9 x 9 x 2 studs.
- **Key parts:** 44728 1x2-2x2 bracket, the only part; its plate is gripped by the neighbour's flange studs
- **Mount:** The frame stands in a vertical plane (X-Y for items 0-15), 2 studs deep along Z. The 1x2 plate studs face outward on all four sides and can take parts. The method of anchoring it to a base is not shown.
- **Adapt:** Change the number of brackets per side to resize, keeping all four sides equal so it closes. A single side works as a diagonal staircase edge.

## Place it

```json
"assets": ["../../examples/techniques/0007-bracket-square-frame/model.mpd"]

{"id": "bracket-square-frame", "ref": "0007 - square-frame.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [116.558, -48, -5.636]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0007 - square-frame.ldr` | result | Closed ring of 16 brackets, 4 per side, alternating yellow and orange. | `"under": {"stud_at": [116.558, -48, -5.636]}`; 2 studs fit a host |
| `0007 - square-frame-turned.ldr` | other view | The same 16-bracket ring turned 45 deg about the vertical, a second view. | – |

Source: [brick.camp 0007](https://brick.camp/entry/bracket-toples-frame/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0007",
 "title": "Tilted square frame from interlocked brackets",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a diagonal or rotated square ring using only orthogonal parts. Each 44728 bracket's 8 LDU horizontal plate is held in the 8 LDU gap between the two stud rows on the next bracket's 2x2 flange. This gives a fixed staircase step of 3 plates by 2 plates. At each corner the bracket turns 90 deg, so four equal staircases close into a square tilted against the grid.",
 "aliases": ["technique:0007"],
 "families": ["technique", "rings"],
 "subjects": ["tilted square", "bracket frame", "diagonal frame", "plate between studs", "ToPLES", "diamond ring", "staircase brackets", "rhombus window", "square ring", "picture frame", "diamond window frame"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["44728"],
 "section": "0007 - square-frame.ldr",
 "model": "examples/techniques/0007-bracket-square-frame/model.mpd",
 "model_sha256": "22879600847d8d3e3adf0eceb285989170b897cf1ee261020f74060dd5152869",
 "parts_digest": "156add4c431558c5",
 "preview": "examples/techniques/0007-bracket-square-frame/image.png",
 "source": "https://brick.camp/entry/bracket-toples-frame/"
}]
```

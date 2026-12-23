# Large hexagon wall frame with hinge bricks

![Large hexagon wall frame with hinge bricks](image.png)

- **Need:** I need a big 60-degree hexagon that still locks to the stud grid
- **How it works:** Each wall is a row of bricks between two rows of plates, and 1x4 hinge bricks at the six corners turn the next wall by 60 degrees. Long 2x16 plates bridge two opposite walls on studs, which fixes the angles; this works because 26/15 approximates sqrt(3) closely, so the opposite wall rows fall on the grid.
- **Numbers:** 6 sides, 60 deg turns. Pivot to pivot 300 LDU (15 studs). Across pivot corners 600 LDU, across pivot flats 519.6 LDU. Opposite wall stud rows 539.7 LDU apart (27 studs, outer 28). Walls 40 LDU high (5 plates), 48 with tie plates. Overall about 32 x 28 studs. Tie strips 260 LDU (13 studs) apart.
- **Key parts:** 3830 hinge brick 1x4 base: starts the next wall at each corner; 3831 hinge brick 1x4 top: ends the previous wall at each corner; 3666 1x6 plates, top and bottom courses of each wall; 3623 1x3 plate completing each 15-stud course; 3009 1x6 brick in the middle course; 3010 1x4 brick in the middle course; 3005 1x1 brick in the middle course; 4282 2x16 plates tying two opposite walls so the hexagon is rigid
- **Mount:** Studs up (-y). Top studs are free on the four walls without ties, and on the tie strips. Bottom plate undersides are free all round.
- **Adapt:** Change the wall length while keeping the opposite-wall spacing close to a whole number of studs (ratios near sqrt(3), such as 26/15). Add courses for height. Ties can be placed at other studs along the walls.
- **Care:** As modelled, the two 2x16 plates of each tie strip occupy the same space over 80 LDU (4 studs). A real build needs a 28-stud run, for example 2x16 plus 2x12.

## Place it

```json
"assets": ["../../examples/techniques/0048-large-hexagon/model.mpd"]

{"id": "large-hexagon", "ref": "0048.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [20, 32, 20]}}
```

Its colours: 14 Yellow, 4 Red, 25 Orange, 71 Light_Bluish_Grey. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0048.ldr` | result | Six walls of plates and bricks joined by hinge bricks, with two tie strips across opposite walls. | `"on": {"socket_at": [20, 32, 20]}`; 30 undersides fit a host; keep X -318 to 318, Z -550 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0048](https://brick.camp/entry/hinged-32x28-hexagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0048",
 "title": "Large hexagon wall frame with hinge bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need a big 60-degree hexagon that still locks to the stud grid. Each wall is a row of bricks between two rows of plates, and 1x4 hinge bricks at the six corners turn the next wall by 60 degrees. Long 2x16 plates bridge two opposite walls on studs, which fixes the angles; this works because 26/15 approximates sqrt(3) closely, so the opposite wall rows fall on the grid.",
 "aliases": ["technique:0048"],
 "families": ["technique", "rings"],
 "subjects": ["hexagon", "60 degree wall", "hinge brick polygon", "hexagonal base", "large hex frame", "angled walls", "sqrt 3 approximation", "six-sided building", "hexagonal tower", "pavilion floor"],
 "techniques": ["stud turn 60", "polygon 6"],
 "key_parts": ["3005", "3009", "3010", "3623", "3666", "3830", "3831", "4282"],
 "section": "0048.ldr",
 "model": "examples/techniques/0048-large-hexagon/model.mpd",
 "model_sha256": "20ef5bcf78ac9ddc935348dade51e0540438c4dfb69098d3bc587d11d24800e8",
 "parts_digest": "7aec4d50dfde4af1",
 "preview": "examples/techniques/0048-large-hexagon/image.png",
 "source": "https://brick.camp/entry/hinged-32x28-hexagon/"
}]
```

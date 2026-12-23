# Large octagon 43 studs across from hinged walls

![Large octagon 43 studs across from hinged walls](image.png)

- **Need:** a big eight-sided wall or tower footprint
- **How it works:** Eight straight walls are joined by 1 x 4 hinge bricks set to 45 degrees at each corner. Plates above and below lock each wall to its hinges, and a lattice of 2 x 16 plates on top braces all sides on the stud grid.
- **Numbers:** 8 sides, 45 degrees per corner; 17 studs (340 LDU) between hinge pivots per side; diagonal sides span 12 x 12 studs (17/12 approximates root 2); 820 LDU between opposite pivot lines; about 43 x 43 studs; walls 5 plates high.
- **Key parts:** 3830 hinge brick top at one end of each wall; 3831 hinge brick base paired with it to make the corner; 3009 1 x 6 brick, wall filler; 3005 1 x 1 brick, completes the wall length; 3460 1 x 8 plate above and below, ties hinge to wall; 3666 1 x 6 plate above and below; 3623 1 x 3 plate completing the 17-stud layer; 4282 2 x 16 plates forming the bracing lattice
- **Mount:** Top studs of the walls and lattice are free and the bottom plates' undersides are free; studs up.
- **Adapt:** Stack more brick and plate courses with hinges at the same corners for a tower. Keep the 17-stud pivot-to-pivot side so it fits the grid.
- **Care:** The fit is a close approximation (26/15 quoted in the source, about 0.1% error), not exact. The grey lattice of plates only ties the walls together.

## Place it

```json
"assets": ["../../examples/techniques/0049-hinged-octagon-43/model.mpd"]

{"id": "hinged-octagon-43", "ref": "0049.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [425.716, 32, -8.469], "roll": 45.0}}
```

Its colours: 14 Yellow, 4 Red, 25 Orange, 71 Light_Bluish_Grey. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0049.ldr` | result | Octagonal ring of hinged walls with a grey plate lattice on top. | `"on": {"socket_at": [425.716, 32, -8.469], "roll": 45.0}`; 68 undersides fit a host; keep X -851 to 10, Z -431 to 431 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0049](https://brick.camp/entry/hinged-43x43-octagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0049",
 "title": "Large octagon 43 studs across from hinged walls",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a big eight-sided wall or tower footprint. Eight straight walls are joined by 1 x 4 hinge bricks set to 45 degrees at each corner. Plates above and below lock each wall to its hinges, and a lattice of 2 x 16 plates on top braces all sides on the stud grid.",
 "aliases": ["technique:0049"],
 "families": ["technique", "rings"],
 "subjects": ["large octagon", "octagonal tower base", "gazebo or keep footprint", "eight sided building", "45 degree walls", "round arena outline", "fountain or pool rim", "hinged wall on the stud grid"],
 "techniques": ["stud turn 45", "polygon 8"],
 "key_parts": ["3005", "3009", "3460", "3623", "3666", "3830", "3831", "4282"],
 "section": "0049.ldr",
 "model": "examples/techniques/0049-hinged-octagon-43/model.mpd",
 "model_sha256": "0b85c84c52fa449bedfb9d271c41fb76bd4f2afe599217dede4b07ea7baf56de",
 "parts_digest": "282564b86fa01532",
 "preview": "examples/techniques/0049-hinged-octagon-43/image.png",
 "source": "https://brick.camp/entry/hinged-43x43-octagon/"
}]
```

# Round 16-sided ring from swivel hinges with cross spokes

![Round 16-sided ring from swivel hinges with cross spokes](image.png)

- **Need:** I need a nearly circular ring for a round tower or roof
- **How it works:** Sixteen 1x4 swivel hinge plates alternate between two plate layers so that the halves of neighbouring hinges stack stud to stud along each 2-stud side, each turning 22.5 degrees. Two plate crosses, one below and one above, offset 45 degrees by a centre pair of 4x4 parts, reach the rim and fix the circle, and 1x2 plates cover the remaining sides.
- **Numbers:** 16 sides, 22.5 deg per joint; upper cross at 45 deg to lower. Pivot radius about 102 LDU, side about 40 LDU (2 studs). Rim plates centred at radius 110, outer about 120 (diameter about 240 LDU). Height 32 LDU (4 plates). 12 rim plates per face.
- **Key parts:** 2429 swivel hinge base half; 2430 swivel hinge top half; 2445 2x12 plate: long spoke of each cross; 78329 1x5 plates, paired to make the side arms of each cross; 61485 lower 4x4 centre part under the upper cross; 60474 upper 4x4 centre part, set at 45 degrees; 3023b 1x2 rim plates on the outer sides above and below the hinges
- **Mount:** Axis vertical, studs up (-y). The lower cross and lower rim offer undersides on the grid axes; upper rim studs and the upper cross studs (at 45 degrees) are free.
- **Adapt:** Use the 16 upper rim positions to start roof panels or wall facets. Stack rings for height. Other diameters need longer hinge sides and matching spoke lengths.
- **Care:** Angles and positions are rounded.

## Place it

```json
"assets": ["../../examples/techniques/0250-ring-of-16/model.mpd"]

{"id": "ring-of-16", "ref": "0250.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 8, 10]}}
```

Its colours: 14 Yellow, 19 Tan, 71 Light_Bluish_Grey, 72 Dark_Bluish_Grey, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0250.ldr` | result | Sixteen swivel hinges closed into a ring, held on eight sides by two crosses of plates. | `"on": {"socket_at": [-10, 8, 10]}`; 44 undersides fit a host; keep X -110 to 130, Z -130 to 110 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0250](https://brick.camp/entry/swivel-hinges-hexadecagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0250",
 "title": "Round 16-sided ring from swivel hinges with cross spokes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need a nearly circular ring for a round tower or roof. Sixteen 1x4 swivel hinge plates alternate between two plate layers so that the halves of neighbouring hinges stack stud to stud along each 2-stud side, each turning 22.5 degrees. Two plate crosses, one below and one above, offset 45 degrees by a centre pair of 4x4 parts, reach the rim and fix the circle, and 1x2 plates cover the remaining sides.",
 "aliases": ["technique:0250"],
 "families": ["technique", "rings"],
 "subjects": ["circle", "hexadecagon", "16 sided ring", "round tower roof", "swivel hinge circle", "22.5 degrees", "octagonal roof base", "round roof", "round tower ring", "16-gon", "carousel"],
 "techniques": ["stud turn 23", "stud turn 45", "circle", "polygon 16"],
 "key_parts": ["2429", "2430", "2445", "3023b", "60474", "61485", "78329"],
 "section": "0250.ldr",
 "model": "examples/techniques/0250-ring-of-16/model.mpd",
 "model_sha256": "755bcbb284b73b415e5736dad030460a61d9b9d5b77cae5ffd7d8f10b572bac6",
 "parts_digest": "b6dc9c128f82e4ca",
 "preview": "examples/techniques/0250-ring-of-16/image.png",
 "source": "https://brick.camp/entry/swivel-hinges-hexadecagon/"
}]
```

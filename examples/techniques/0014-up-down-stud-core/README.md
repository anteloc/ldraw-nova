# 2x2 one-brick core with studs up and down

![2x2 one-brick core with studs up and down](image.png)

- **Need:** a 2x2 brick-high block with studs on top and bottom
- **How it works:** Two clip plates grip the bar handle of a 1x1 handle brick, one upright and one upside down. A 1x2 plate and two 1x1 plates, studs down, fill the column behind, so the block shows studs both upward and downward.
- **Numbers:** Studs tilted 180 degrees. Overall 40 x 40 x 24 LDU (2 x 2 studs, 1 brick). 6 parts.
- **Key parts:** 2921 1x1 brick with a vertical bar handle; 4085b thin U-clip plates holding the handle, facing up and down; 3023b 1x2 plate, studs down, carrying the lower layer; 3024 1x1 plates filling above and below the 1x2 plate
- **Mount:** Two studs face up and two face down; the remaining positions show sockets, including under the handle brick. Sides are smooth apart from the clip and handle.
- **Adapt:** Use as the core of a six-sided stud cube with brackets above and below. The clips must stay on the handle bar, one plate apart from each other in height.
- **Care:** The upper clip plate has no stud or socket joint; only the clip holds it.

## Place it

```json
"assets": ["../../examples/techniques/0014-up-down-stud-core/model.mpd"]

{"id": "up-down-stud-core", "ref": "0014 - up-down-stud-core.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [3, 24, 3]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0014 - up-down-stud-core.ldr` | result | Assembled 2x2 block, one brick high, studs up and down. | `"on": {"socket_at": [3, 24, 3]}`; 1 underside fits a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0014 - core-exploded.ldr` | exploded view | Same six parts with the layers pulled apart. | – |

Source: [brick.camp 0014](https://brick.camp/entry/clip-handle-snot-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0014",
 "title": "2x2 one-brick core with studs up and down",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a 2x2 brick-high block with studs on top and bottom. Two clip plates grip the bar handle of a 1x1 handle brick, one upright and one upside down. A 1x2 plate and two 1x1 plates, studs down, fill the column behind, so the block shows studs both upward and downward.",
 "aliases": ["technique:0014"],
 "families": ["technique", "directions"],
 "subjects": ["studs on top and bottom", "reverse stud direction in one brick height", "clip on bar handle SNOT", "build upward and downward", "double sided 2x2 block", "flip studs upside down", "compact stud inverter"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["2921", "3023b", "3024", "4085b"],
 "section": "0014 - up-down-stud-core.ldr",
 "model": "examples/techniques/0014-up-down-stud-core/model.mpd",
 "model_sha256": "6f00756e07227fc14f5e97e4c687691e27f7e09d24322f6e08f42dc4a4f0b3a0",
 "parts_digest": "54fa705fedb4cbfb",
 "preview": "examples/techniques/0014-up-down-stud-core/image.png",
 "source": "https://brick.camp/entry/clip-handle-snot-cube/"
}]
```

# Two plates upside down to each other, studs between studs

![Two plates upside down to each other, studs between studs](image.png)

- **Need:** join studs to studs to get a bottom face pointing up
- **How it works:** Four 1 x 1 bricks with studs on four sides lie on their sides in a pinwheel, each taking the next one's stud in its underside. A 2 x 2 plate turned 45 degrees meets this block from above and another upside down from below, its four studs wedging between the block's side studs.
- **Numbers:** Plates turned 45 degrees and flipped 180 degrees to each other; block 44 x 44 LDU with side studs 24 LDU apart; stack 44 LDU high; 6 parts.
- **Key parts:** 4733 1 x 1 bricks with side studs forming the pinwheel core; 3022 2 x 2 plates whose studs sit between the core's studs
- **Mount:** Both plates present their undersides outward, one up and one down. The core's outward studs face the four horizontal sides, two per side at 24 LDU spacing.
- **Adapt:** Use the pinwheel wherever studs face both ways; the 45 degree turn of the plates to the core must stay.
- **Care:** The plate studs are only held by friction between studs, not by a normal stud and socket joint.

## Place it

```json
"assets": ["../../examples/techniques/0062-studs-to-studs-sandwich/model.mpd"]

{"id": "studs-to-studs-sandwich", "ref": "0062 - studs-to-studs-sandwich.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [48, -20, 55.858], "roll": 45.0}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0062 - stud-sandwich-apart.ldr` | exploded view | Core of four bricks with the two plates lifted off above and below. | – |
| `0062 - studs-to-studs-sandwich.ldr` | result | Assembled sandwich: pinwheel core between two plates turned 45 degrees. | `"on": {"socket_at": [48, -20, 55.858], "roll": 45.0}`; 4 undersides fit a host |

Source: [brick.camp 0062](https://brick.camp/entry/2x2-studs-sandwich/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0062",
 "title": "Two plates upside down to each other, studs between studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "join studs to studs to get a bottom face pointing up. Four 1 x 1 bricks with studs on four sides lie on their sides in a pinwheel, each taking the next one's stud in its underside. A 2 x 2 plate turned 45 degrees meets this block from above and another upside down from below, its four studs wedging between the block's side studs.",
 "aliases": ["technique:0062"],
 "families": ["technique", "directions"],
 "subjects": ["studs to studs connection", "plate upside down on top", "bottom facing both up and down", "reverse build direction", "two sided small cube", "plate rotated 45 degrees", "friction fit between studs", "tiny core with studs outward"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3022", "4733"],
 "section": "0062 - studs-to-studs-sandwich.ldr",
 "model": "examples/techniques/0062-studs-to-studs-sandwich/model.mpd",
 "model_sha256": "edbc4dc6102ec2cdea4cf978334c82927830d57ec84cb5673f60b57ac5c8298c",
 "parts_digest": "c105936e745273e2",
 "preview": "examples/techniques/0062-studs-to-studs-sandwich/image.png",
 "source": "https://brick.camp/entry/2x2-studs-sandwich/"
}]
```

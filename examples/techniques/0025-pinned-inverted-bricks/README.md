# Pin two Technic bricks side by side, one upside down

![Pin two Technic bricks side by side, one upside down](image.png)

- **Need:** studs up and studs down in a 2 wide beam
- **How it works:** Two friction pins go through the outer side holes of a 1x4 Technic brick into a second one that is upside down beside it. Because the holes sit off the brick's mid height, the inverted brick ends up 4 LDU higher.
- **Numbers:** Studs tilted 180 degrees. Inverted brick offset 4 LDU upward; combined body height 28 LDU. 80 x 40 LDU (4 x 2 studs). Pins 40 LDU apart.
- **Key parts:** 3701 1x4 Technic bricks, one upright and one inverted; 4459 friction pins joining them through the side holes
- **Mount:** Studs of one brick face up and of the other face down; both sets and the opposite undersides are free.
- **Adapt:** Use longer Technic bricks with more pins; keep pins in matching holes and allow for the 28 LDU height.
- **Care:** The 28 LDU height and 4 LDU step break the plate grid (8 LDU); plan the surrounding parts for it.

## Place it

```json
"assets": ["../../examples/techniques/0025-pinned-inverted-bricks/model.mpd"]

{"id": "pinned-inverted-bricks", "ref": "0025 - pinned-inverted-bricks.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [8.883, 16, -8.481]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0025 - pinned-inverted-bricks.ldr` | result | Two pinned 1x4 Technic bricks, one with studs up and one with studs down. | `"on": {"socket_at": [8.883, 16, -8.481]}`; 4 undersides fit a host; keep X -50 to 30, Z -10 to 26 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0025 - pinned-inverted-bricks-exploded.ldr` | exploded view | The two bricks pulled apart with the pins in the rear one. | – |

Source: [brick.camp 0025](https://brick.camp/entry/technic-bricks-pinned-inverted/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0025",
 "title": "Pin two Technic bricks side by side, one upside down",
 "kind": "technique",
 "scope": "construction",
 "lesson": "studs up and studs down in a 2 wide beam. Two friction pins go through the outer side holes of a 1x4 Technic brick into a second one that is upside down beside it. Because the holes sit off the brick's mid height, the inverted brick ends up 4 LDU higher.",
 "aliases": ["technique:0025"],
 "families": ["technique", "directions"],
 "subjects": ["studs facing up and down", "reverse stud direction", "beam with studs both sides", "upside down brick beside brick", "small height offset 4 units", "technic pin inverter", "hull bottom and top", "snot 180 with technic bricks"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3701", "4459"],
 "section": "0025 - pinned-inverted-bricks.ldr",
 "model": "examples/techniques/0025-pinned-inverted-bricks/model.mpd",
 "model_sha256": "293ad5d4b221d52c6072a05889d3d16b9c2cae4f37eceaf2477d9604a317e8c2",
 "parts_digest": "2b45f8ede52e118d",
 "preview": "examples/techniques/0025-pinned-inverted-bricks/image.png",
 "source": "https://brick.camp/entry/technic-bricks-pinned-inverted/"
}]
```

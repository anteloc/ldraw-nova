# Clip and handle frame around two bricks

![Clip and handle frame around two bricks](image.png)

- **Need:** thin block with side studs and matching caps, held by clips
- **How it works:** Two 1 x 2 bricks stand on end back to back, each carrying two round handle plates on its studs. Tiles, 1 x 1 clip plates and 1 x 2 plates cap the top and bottom, and the four clips grip the four handles to hold the stack together.
- **Numbers:** 88 LDU tall (11 plates), 64 LDU wide (8 plates), 1 stud (20 LDU) deep. Side studs at 20 LDU spacing on two opposite sides. 14 parts.
- **Key parts:** 26047 side plate whose handle reaches to a clip and whose stud faces out; 6019 clip plate gripping a handle; 3004 back-to-back core giving studs both ways; 3069b smooth separator against the brick ends; 3023b end cap joining the two clip plates
- **Mount:** Two studs face out on each of two opposite sides. Top and bottom are plate undersides, one facing up and one down; front and back are smooth.
- **Adapt:** Repeat side by side in depth every 20 LDU. Keep the 40 LDU core height and three plate-high caps so the handles meet the clips.

## Place it

```json
"assets": ["../../examples/techniques/0160-clip-framed-core/model.mpd"]

{"id": "clip-framed-core", "ref": "0160 - clip-framed-core.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [20, 66, 100]}}
```

Its colours: 14 Yellow, 0 Black, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0160 - clip-framed-core.ldr` | result | Assembled upright frame with two studs out on each of two sides. | `"on": {"socket_at": [20, 66, 100]}`; 2 undersides fit a host |
| `0160 - clip-framed-core-exploded.ldr` | exploded view | The same parts pulled apart to show the order of assembly. | – |

Source: [brick.camp 0160](https://brick.camp/entry/clip-handle-plates-1x1-framing-1x2-bricks/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0160",
 "title": "Clip and handle frame around two bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "thin block with side studs and matching caps, held by clips. Two 1 x 2 bricks stand on end back to back, each carrying two round handle plates on its studs. Tiles, 1 x 1 clip plates and 1 x 2 plates cap the top and bottom, and the four clips grip the four handles to hold the stack together.",
 "aliases": ["technique:0160"],
 "families": ["technique", "directions"],
 "subjects": ["snot both sides", "studs facing left and right", "upside down bottom", "clip handle connection", "narrow pillar with side studs", "undersides top and bottom", "11 plate tall column core", "locking frame"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["26047", "3004", "3023b", "3069b", "6019"],
 "section": "0160 - clip-framed-core.ldr",
 "model": "examples/techniques/0160-clip-framed-core/model.mpd",
 "model_sha256": "ae0d4c263cfc836e6c6cf4ec78f7aca16aac9fc3b2042273a70268633a917406",
 "parts_digest": "ff0f59681b8c8381",
 "preview": "examples/techniques/0160-clip-framed-core/image.png",
 "source": "https://brick.camp/entry/clip-handle-plates-1x1-framing-1x2-bricks/"
}]
```

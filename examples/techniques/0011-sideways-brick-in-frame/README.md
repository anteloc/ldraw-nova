# Box a sideways brick inside a brick frame

![Box a sideways brick inside a brick frame](image.png)

- **Need:** I need side-facing studs set into a wall of normal bricks
- **How it works:** A frame is built from two 2x4 plates joined by stacked 1x2 bricks at both ends, leaving a 40 x 40 LDU opening. A tile covers the bottom studs, and a plate + 2x2 brick + plate core, turned 90 deg, fills the opening with studs facing front and back. No stud holds the core to the frame; it is boxed in by its exact fit.
- **Numbers:** Studs tilted 90 deg. Opening 40 x 40 LDU (2 brick heights minus one 8 LDU tile). Core depth 8 + 24 + 8 = 40 LDU. Overall 4 x 2 studs x 8 plates (80 x 40 x 64 LDU). 10 parts.
- **Key parts:** 3020 2x4 plates closing the frame top and bottom; 3004 1x2 bricks, two stacked at each end as posts; 3068b 2x2 tile that lowers the opening floor to make it exactly 40 LDU high; 3003 2x2 brick on its side, core with side studs; 3022 2x2 plates on the front and back of the core, bringing its depth to 40 LDU
- **Mount:** The bottom 2x4 plate underside goes on studs below, and the top 2x4 plate offers 8 studs up. The core studs face horizontally (-Z in the model).
- **Adapt:** Widen the end posts or the plates for a longer wall. With the two face plates the core shows studs flush on the front and reaches the back face.

## Place it

```json
"assets": ["../../examples/techniques/0011-sideways-brick-in-frame/model.mpd"]

{"id": "sideways-brick-in-frame", "ref": "0011 - assembled-frame.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-185, 93, -122]}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0011 - exploded-frame-and-core.ldr` | exploded view | All 10 parts pulled apart: core brick, tile, bottom and top plates, four posts, two face plates. | – |
| `0011 - assembled-frame.ldr` | result | Assembled frame with tile and sideways 2x2 brick; the two 2x2 face plates are omitted. | `"on": {"socket_at": [-185, 93, -122]}`; 8 undersides fit a host |

Source: [brick.camp 0011](https://brick.camp/entry/brick-tilted-in-brick-frame/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0011",
 "title": "Box a sideways brick inside a brick frame",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need side-facing studs set into a wall of normal bricks. A frame is built from two 2x4 plates joined by stacked 1x2 bricks at both ends, leaving a 40 x 40 LDU opening. A tile covers the bottom studs, and a plate + 2x2 brick + plate core, turned 90 deg, fills the opening with studs facing front and back. No stud holds the core to the frame; it is boxed in by its exact fit.",
 "aliases": ["technique:0011"],
 "families": ["technique", "directions"],
 "subjects": ["side studs inside a brick wall", "sideways brick in wall", "side studs in wall", "tilted brick", "captive brick", "90 degree insert", "2 bricks minus tile", "brick on its side in a wall", "sideways insert", "studs facing out of a wall"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["3003", "3004", "3020", "3022", "3068b"],
 "section": "0011 - assembled-frame.ldr",
 "model": "examples/techniques/0011-sideways-brick-in-frame/model.mpd",
 "model_sha256": "45f602b620992280593e9bd1861dc9bdfbc19b27aaf67f1e709f8cccf1a9f6cd",
 "parts_digest": "caa0f02a77ca2f2a",
 "preview": "examples/techniques/0011-sideways-brick-in-frame/image.png",
 "source": "https://brick.camp/entry/brick-tilted-in-brick-frame/"
}]
```

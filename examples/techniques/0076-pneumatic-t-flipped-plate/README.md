# Upside-down plate hung under a brick by pneumatic T-pieces

![Upside-down plate hung under a brick by pneumatic T-pieces](image.png)

- **Need:** Studs facing up and down on a one brick high block
- **How it works:** A 1 x 2 plate with offset hollow studs sits on a 1 x 2 brick. A second one lies upside down under the brick, and the straight pins of two pneumatic T-pieces plug into the hollow studs of both plates, holding the lower plate with its studs down.
- **Numbers:** Studs tilted 180 degrees. About 4 studs wide (80), 1 brick body deep, 5 plates high (40: plate 8 + brick 24 + plate 8). T-pieces at x -30 and +30, 10 behind the brick centre line.
- **Key parts:** 4590 1 x 2 plate with two offset hollow studs that take the T-piece pins; 4697b pneumatic T-piece whose straight pins link the two plates; side nozzle left free; 3004 1 x 2 brick spacer between the plates
- **Mount:** Two studs free on top (-Y) and the lower plate's studs face down (+Y). The T-pieces' side nozzles stick out sideways and are free.
- **Adapt:** Replace the brick by another spacer of the same 24 height so the 40 between the two plate origins stays.
- **Care:** The bottom plate is not stud-joined to the brick; only the T-pieces hold it.

## Place it

```json
"assets": ["../../examples/techniques/0076-pneumatic-t-flipped-plate/model.mpd"]

{"id": "pneumatic-t-flipped-plate", "ref": "0076 - pneumatic-t-flipped-plate.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-30, -8, 10]}}
```

Its colours: 4 Red, 71 Light_Bluish_Grey, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0076 - pneumatic-t-flipped-plate.ldr` | result | Brick between an upright and a flipped hollow-stud plate, clamped by a T-piece at each end. | `"under": {"stud_at": [-30, -8, 10]}`; 2 studs fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0076 - pneumatic-t-flipped-plate-exploded.ldr` | exploded view | The same five parts pulled apart to show how the pins enter the plates. | – |

Source: [brick.camp 0076](https://brick.camp/entry/pneumatic-t-and-plate-1x4-offset-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0076",
 "title": "Upside-down plate hung under a brick by pneumatic T-pieces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Studs facing up and down on a one brick high block. A 1 x 2 plate with offset hollow studs sits on a 1 x 2 brick. A second one lies upside down under the brick, and the straight pins of two pneumatic T-pieces plug into the hollow studs of both plates, holding the lower plate with its studs down.",
 "aliases": ["technique:0076"],
 "families": ["technique", "directions"],
 "subjects": ["studs on top and bottom", "double sided block", "flipped plate under a brick", "side rods on a block", "engine block with pipe stubs", "mechanical greeble with handles", "reverse stud direction"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3004", "4590", "4697b"],
 "section": "0076 - pneumatic-t-flipped-plate.ldr",
 "model": "examples/techniques/0076-pneumatic-t-flipped-plate/model.mpd",
 "model_sha256": "ca4ebee8e6b90cb954587906f0eec402d3850c130a976244758abbc3f271929a",
 "parts_digest": "38dc4dd6fbc3cd27",
 "preview": "examples/techniques/0076-pneumatic-t-flipped-plate/image.png",
 "source": "https://brick.camp/entry/pneumatic-t-and-plate-1x4-offset-snot/"
}]
```

# Sideways studs held by jumpers above and below

![Sideways studs held by jumpers above and below](image.png)

- **Need:** Thin panel with studs facing sideways, sockets on top and bottom
- **How it works:** A 2 x 2 plate with holes stands on edge with its studs facing front. The centre stud of one jumper plate enters its top lug hole from above, and another enters its bottom lug hole from below, with the upper jumper turned upside down.
- **Numbers:** Studs tilted 90 and 180 degrees. Overall 40 wide, 56 high (7 plates: 8 + 40 + 8), 20 deep. Jumper fronts are flush with the panel's stud face; jumpers reach 12 behind its back face. Hole axis 10 behind the stud face.
- **Key parts:** 2817 plate 2 x 2 with holes, standing on edge, studs forward; 3794b 1 x 2 jumper plate whose centre stud plugs into a lug hole from above or below
- **Mount:** Outer faces of both jumpers are open undersides: the top takes studs from above and the bottom sits on studs below. Four studs are free facing front (-Z).
- **Adapt:** Repeat side by side in 40 wide units. Keep the 40 spacing between the jumpers' stud faces.

## Place it

```json
"assets": ["../../examples/techniques/0075-jumper-held-side-studs/model.mpd"]

{"id": "jumper-held-side-studs", "ref": "0075 - jumper-held-side-studs.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-9.414, 27.414, 2]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0075 - jumper-held-side-studs.ldr` | result | Upright 2 x 2 plate with holes between a flipped jumper on top and an upright jumper below. | `"on": {"socket_at": [-9.414, 27.414, 2]}`; 2 undersides fit a host |
| `0075 - jumper-held-side-studs-exploded.ldr` | exploded view | The same three parts pulled apart vertically. | – |

Source: [brick.camp 0075](https://brick.camp/entry/plate-with-technic-holes-jumper-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0075",
 "title": "Sideways studs held by jumpers above and below",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Thin panel with studs facing sideways, sockets on top and bottom. A 2 x 2 plate with holes stands on edge with its studs facing front. The centre stud of one jumper plate enters its top lug hole from above, and another enters its bottom lug hole from below, with the upper jumper turned upside down.",
 "aliases": ["technique:0075"],
 "families": ["technique", "directions"],
 "subjects": ["studs facing sideways in a thin wall", "SNOT panel one stud deep", "sideways 2x2 studs between plates", "bracket substitute", "plug stud into side hole", "front facing detail panel", "vehicle grille mount"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2817", "3794b"],
 "section": "0075 - jumper-held-side-studs.ldr",
 "model": "examples/techniques/0075-jumper-held-side-studs/model.mpd",
 "model_sha256": "e7f44501ab2f7c95a1e68990f2b109ca5f94408c48a2134513eed92c280b3102",
 "parts_digest": "a5bcbcc83e38df61",
 "preview": "examples/techniques/0075-jumper-held-side-studs/image.png",
 "source": "https://brick.camp/entry/plate-with-technic-holes-jumper-snot/"
}]
```

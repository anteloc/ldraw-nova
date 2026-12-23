# Angled wall panel at 60 degrees on roof hinge

![Angled wall panel at 60 degrees on roof hinge](image.png)

- **Need:** I want a sloped stud panel on a wall edge, held firmly
- **How it works:** The 4x4 hinge plate carries the 1x4 hinge plate on its finger hinge. Underneath, a 1x4 brick with side studs hangs from the 4x4 plate and carries two sideways 1x4 bricks and two cheese slopes, whose slope face backs the flap at its angle.
- **Numbers:** Flap studs tilted about 59 deg from up, about 31 deg from vertical. About 5 x 4 studs, 4 plates. Sideways bricks are 20 LDU tall, 4 LDU short of the 24 LDU side-stud brick.
- **Key parts:** 4213 hinge plate 4x4: fixed top carrying the hinge; 4315 hinge plate 1x4: the tilted flap; 30414 brick 1x4 with studs on one side: starts the sideways stack; 3010 two 1x4 bricks laid sideways as spacers; 85984 1x2 cheese slopes whose face supports the flap angle
- **Mount:** Up is -y; the flap faces -z. Free: top studs of the 4x4 plate, the four flap studs at about 60 degrees, and the underside of the side-stud brick at the rear.
- **Adapt:** Widen in 4-stud hinge units or repeat along a wall. The number of sideways bricks or plates sets the depth of the stop relative to the hinge.

## Place it

```json
"assets": ["../../examples/techniques/0224-angled-panel/model.mpd"]

{"id": "angled-panel", "ref": "0224.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 18.588, 45.424]}}
```

Its colours: 4 Red, 7 Light_Grey, 0 Black, 19 Tan, 14 Yellow, 25 Orange. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0224.ldr` | result | Hinged flap at about 60 degrees, backed by sideways bricks and two cheese slopes under a 4 x 4 hinge plate. | `"on": {"socket_at": [-10, 18.588, 45.424]}`; 4 undersides fit a host |

Source: [brick.camp 0224](https://brick.camp/entry/hinge-plate-4x4-1x4-cheese-angle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0224",
 "title": "Angled wall panel at 60 degrees on roof hinge",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a sloped stud panel on a wall edge, held firmly. The 4x4 hinge plate carries the 1x4 hinge plate on its finger hinge. Underneath, a 1x4 brick with side studs hangs from the 4x4 plate and carries two sideways 1x4 bricks and two cheese slopes, whose slope face backs the flap at its angle.",
 "aliases": ["technique:0224"],
 "families": ["technique", "angles"],
 "subjects": ["angled wall", "60 degree panel", "cheese slope support", "vehicle roof hinge", "sloped studs", "SNOT backing", "4213 hinge", "sloped wall", "leaning wall", "vehicle side panel"],
 "techniques": ["stud tilt 60"],
 "key_parts": ["3010", "30414", "4213", "4315", "85984"],
 "section": "0224.ldr",
 "model": "examples/techniques/0224-angled-panel/model.mpd",
 "model_sha256": "3206e29fa587855ff0e99b38560e338d0cdfe78d88d6ff322ccc727443388dfd",
 "parts_digest": "31a98146172d89c9",
 "preview": "examples/techniques/0224-angled-panel/image.png",
 "source": "https://brick.camp/entry/hinge-plate-4x4-1x4-cheese-angle/"
}]
```

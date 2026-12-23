# Minifig leg turns two plates at right angles

![Minifig leg turns two plates at right angles](image.png)

- **Need:** a tiny sideways corner joining two plates at 90 degrees
- **How it works:** A 1 x 1 plate presses its stud into the sole of a minifigure leg, and a 1 x 2 plate presses its studs into the holes in the back of the same leg. The two sockets face at right angles, so the plates end up perpendicular to each other.
- **Numbers:** Plates at 90 degrees. The 1 x 2 plate ends flush with the inner face of the 1 x 1 plate on the sole. The 1 x 1 plate's edge starts level with the 1 x 2 plate's studded face. Plate thickness 8 LDU. About 2 studs long, 1 brick high, 1 stud deep.
- **Key parts:** 3817c minifigure left leg with stud holes in the sole and the back; 3023b 1 x 2 plate plugged into the back of the leg; 3024 1 x 1 plate plugged into the sole
- **Mount:** Both plates point their studs into the leg, so their free faces are undersides: they can sit on studs of the larger model in two directions at right angles. The leg's hip end is also exposed.
- **Adapt:** Use either leg in any colour, or replace the plates with longer plates or bricks while keeping the same studs in the sole and the back holes.
- **Care:** The leg is a figure part, so check its colour shows acceptably where the gap is visible.

## Place it

```json
"assets": ["../../examples/techniques/0225-minifig-leg-snot/model.mpd"]

{"id": "minifig-leg-snot", "ref": "0225.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-13.987, 3.335, -14.24], "socket_axis": "-Z"}}
```

Its colours: 57 Trans_Orange, 1 Blue, 46 Trans_Yellow. Add `"recolour": {"57": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0225.ldr` | result | Minifigure leg holding a 1 x 2 plate and a 1 x 1 plate at right angles. | `"on": {"socket_at": [-13.987, 3.335, -14.24], "socket_axis": "-Z"}`; 2 undersides fit a host |

Source: [brick.camp 0225](https://brick.camp/entry/minifig-leg-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0225",
 "title": "Minifig leg turns two plates at right angles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny sideways corner joining two plates at 90 degrees. A 1 x 1 plate presses its stud into the sole of a minifigure leg, and a 1 x 2 plate presses its studs into the holes in the back of the same leg. The two sockets face at right angles, so the plates end up perpendicular to each other.",
 "aliases": ["technique:0225"],
 "families": ["technique", "directions"],
 "subjects": ["minifigure leg as connector", "sideways building in a tiny space", "plates at right angles", "90 degree corner two plates", "use a figure leg as a bracket", "compact stud direction change", "small detail facing sideways"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["3023b", "3024", "3817c"],
 "section": "0225.ldr",
 "model": "examples/techniques/0225-minifig-leg-snot/model.mpd",
 "model_sha256": "df5633daad99d683707abe1057c5d758b61592235c30016ac9f05c27db657cd0",
 "parts_digest": "6d9d6c787d7c3fdb",
 "preview": "examples/techniques/0225-minifig-leg-snot/image.png",
 "source": "https://brick.camp/entry/minifig-leg-snot/"
}]
```

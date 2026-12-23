# Join two plates underside to underside with levers

![Join two plates underside to underside with levers](image.png)

- **Need:** thin plate with studs on both top and bottom
- **How it works:** Two 4593 control levers lie flat, 20 LDU apart, inside the underside of one 4x4 plate. A second 4x4 plate, turned upside down, closes over them, so the levers are gripped between the underside tubes and the studs face up and down.
- **Numbers:** Studs tilted 180 degrees. Closed thickness 16 LDU (2 plates). 80 x 80 LDU (4 x 4 studs). Levers at 10 LDU either side of centre, on the plane where the plates meet.
- **Key parts:** 4593 lever laid flat between the underside tubes; holds both plates together; 3031 4x4 plates placed underside to underside
- **Mount:** Studs are free on both the top and the bottom face; build upward on one and downward on the other.
- **Adapt:** Use larger plates with more levers; keep the levers flat between the underside tubes and the plates closed to 16 LDU total.
- **Care:** The model data finds no joint: the levers hold by friction between tubes. The two plates have no stud connection to each other.

## Place it

```json
"assets": ["../../examples/techniques/0022-lever-inverted-plates/model.mpd"]

{"id": "lever-inverted-plates", "ref": "0022 - lever-inverted-plates.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-10, 2, -10]}}
```

Its colours: 4 Red, 14 Yellow, 25 Orange. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0022 - lever-inverted-plates.ldr` | result | Closed sandwich of two 4x4 plates with two levers hidden inside. | `"under": {"stud_at": [-10, 2, -10]}`; 16 studs fit a host |
| `0022 - lever-inverted-plates-exploded.ldr` | exploded view | Top plate lifted off to show the two levers lying in the lower plate. | – |

Source: [brick.camp 0022](https://brick.camp/entry/plate-lever-sandwich/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0022",
 "title": "Join two plates underside to underside with levers",
 "kind": "technique",
 "scope": "construction",
 "lesson": "thin plate with studs on both top and bottom. Two 4593 control levers lie flat, 20 LDU apart, inside the underside of one 4x4 plate. A second 4x4 plate, turned upside down, closes over them, so the levers are gripped between the underside tubes and the studs face up and down.",
 "aliases": ["technique:0022"],
 "families": ["technique", "directions"],
 "subjects": ["studs on both sides thin", "double sided plate", "upside down building thinnest", "invert plate direction", "build downwards from plate", "two plates back to back", "wing with studs top and bottom", "snot 180 degrees thin floor"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3031", "4593"],
 "section": "0022 - lever-inverted-plates.ldr",
 "model": "examples/techniques/0022-lever-inverted-plates/model.mpd",
 "model_sha256": "29677d389dc4a638b72a1791f2f8a81978a9ce4ddf9250606166d119c601ef4c",
 "parts_digest": "8913b3219604a193",
 "preview": "examples/techniques/0022-lever-inverted-plates/image.png",
 "source": "https://brick.camp/entry/plate-lever-sandwich/"
}]
```

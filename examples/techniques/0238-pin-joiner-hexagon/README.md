# Hexagon ring of clip-hinged plates around pins

![Hexagon ring of clip-hinged plates around pins](image.png)

- **Need:** A hexagonal hub or drum with studs on all six sides
- **How it works:** Six pin joiner plates are pinned at 60 degree steps into two stacked wedge belt wheels. Upright plates on their studs make the faces, and neighbouring faces lock bar into clip at each corner.
- **Numbers:** 6 sides at 60 degrees; pins on a 19.7 LDU radius; face plate tops 54 LDU from the axis; each face 2 plates wide (40 LDU) and 40 LDU high; about 7 by 6 studs overall.
- **Key parts:** 4185b Two stacked wheels whose holes set the 60 degree spacing; 4459 Six friction pins from the joiners down into the wheels; 32529 Pin joiner plates carrying each face; 48336 Plate with bar handle at one corner of each face; 60470a Plate with two clips at the other corner of each face
- **Mount:** Each face has 4 studs pointing outward. The wheels keep a central axle hole on the vertical axis, so it can mount on an axle.
- **Adapt:** Stack longer pins and more layers for a taller drum. Keep the 60 degree spacing and the joiner plate positions.

## Place it

```json
"assets": ["../../examples/techniques/0238-pin-joiner-hexagon/model.mpd"]

{"id": "pin-joiner-hexagon", "ref": "0238.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 0 Black, 72 Dark_Bluish_Grey, 10 Bright_Green, 14 Yellow, 71 Light_Bluish_Grey. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0238.ldr` | result | Six-sided ring: wheels and pins at the core, hinged plate pairs around. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0238](https://brick.camp/entry/technic-pin-connector-plate-hexagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0238",
 "title": "Hexagon ring of clip-hinged plates around pins",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A hexagonal hub or drum with studs on all six sides. Six pin joiner plates are pinned at 60 degree steps into two stacked wedge belt wheels. Upright plates on their studs make the faces, and neighbouring faces lock bar into clip at each corner.",
 "aliases": ["technique:0238"],
 "families": ["technique", "rings"],
 "subjects": ["hexagonal drum", "six sided ring", "rocket body with studs around", "60 degree angle build", "hexagon tower section", "turbine or engine hub", "studs facing six directions"],
 "techniques": ["stud tilt 60", "polygon 6"],
 "key_parts": ["32529", "4185b", "4459", "48336", "60470a"],
 "section": "0238.ldr",
 "model": "examples/techniques/0238-pin-joiner-hexagon/model.mpd",
 "model_sha256": "26511a28c1d5fc4c37f9337a8c5a4baf79c944f3c130c53751388cf6c5416551",
 "parts_digest": "63a088b639302efb",
 "preview": "examples/techniques/0238-pin-joiner-hexagon/image.png",
 "source": "https://brick.camp/entry/technic-pin-connector-plate-hexagon/"
}]
```

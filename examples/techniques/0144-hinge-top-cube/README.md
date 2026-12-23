# Cube with studs on four sides from hinge tops

![Cube with studs on four sides from hinge tops](image.png)

- **Need:** A tiny 2 x 2 cube with studs up, down, left and right
- **How it works:** Four 1 x 2 hinge tops face up, down, left and right, and the pins at their ends plug into the hollow studs of two 2 x 2 hinge tops that close the front and back. The four are arranged like a pinwheel, so each pin meets its own stud.
- **Numbers:** Neighbouring stud faces at 90 degrees, opposite ones at 180; opposite stud faces 40 LDU apart (2 studs, 5 plates). Each 1 x 2 face is shifted 10 LDU from the face centre. 2 studs per side, 6 parts.
- **Key parts:** 3938 1 x 2 hinge top forming one studded side, pins at its ends; 6134 2 x 2 hinge top used as an end wall holding four pins
- **Mount:** Two studs face up, down, left and right. The front and back show hinge knuckles and pins, not studs.
- **Adapt:** Join it to a build by any of the four studded faces. Keep the pinwheel order and the 40 LDU spacing.
- **Care:** Faces are only partly covered by their studded plate, so gaps show. The sides rely on pins in hollow studs.

## Place it

```json
"assets": ["../../examples/techniques/0144-hinge-top-cube/model.mpd"]

{"id": "hinge-top-cube", "ref": "0144 - hinge-cube.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [45, -8, -21]}}
```

Its colours: 25 Orange, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0144 - hinge-cube.ldr` | result | Complete cube: four studded hinge tops between two 2 x 2 end walls. | `"under": {"stud_at": [45, -8, -21]}`; 2 studs fit a host |
| `0144 - hinge-cube-cutaway.ldr` | other view | Same cube with one end wall and one side left off to show inside. | – |

Source: [brick.camp 0144](https://brick.camp/entry/hinge-top-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0144",
 "title": "Cube with studs on four sides from hinge tops",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A tiny 2 x 2 cube with studs up, down, left and right. Four 1 x 2 hinge tops face up, down, left and right, and the pins at their ends plug into the hollow studs of two 2 x 2 hinge tops that close the front and back. The four are arranged like a pinwheel, so each pin meets its own stud.",
 "aliases": ["technique:0144"],
 "families": ["technique", "solids"],
 "subjects": ["small cube with studs on four sides", "double sided SNOT core", "studs up and down and sideways", "tiny box from hinges", "inverted studs core", "symmetrical hub", "2x2 almost cube"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polygon 4"],
 "key_parts": ["3938", "6134"],
 "section": "0144 - hinge-cube.ldr",
 "model": "examples/techniques/0144-hinge-top-cube/model.mpd",
 "model_sha256": "32224637b26b2bd8303c989a00bba19dbc7424ada1e211ddec4bd5ae913f9b7a",
 "parts_digest": "0807a9cf65ba11d1",
 "preview": "examples/techniques/0144-hinge-top-cube/image.png",
 "source": "https://brick.camp/entry/hinge-top-cube/"
}]
```

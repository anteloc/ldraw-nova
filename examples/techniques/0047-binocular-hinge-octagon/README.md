# Octagonal column of hinge plates held in binoculars

![Octagonal column of hinge plates held in binoculars](image.png)

- **Need:** a small eight-sided column with studs on every face
- **How it works:** Two 1 x 1 bricks with side studs, one upside down, each carry four minifig binoculars with upright lenses. Eight 1 x 2 hinge tops stand vertically between them, their hinge ends seated in the binocular lens holes, forming an octagon with studs outward.
- **Numbers:** 8 faces; face directions 25 degrees either side of each axis, so steps alternate 50 and 40 degrees; 16 outward studs; about 3 x 3 studs and 4 bricks high; the two bricks 48 LDU apart.
- **Key parts:** 4733 core brick at each end, side studs locate the binoculars; 30162 binoculars: lens holes receive the hinge ends; 3938 hinge top used as a face panel with outward studs
- **Mount:** Sixteen outward studs on the faces; the lower brick's underside faces down and the upper brick's underside faces up.
- **Adapt:** The two caps and eight panels fix the shape; decorate or extend it using the outward studs.
- **Care:** The checks do not recognise its contacts as joints.

## Place it

```json
"assets": ["../../examples/techniques/0047-binocular-hinge-octagon/model.mpd"]

{"id": "binocular-hinge-octagon", "ref": "0047 - binocular-hinge-octagon.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [30, 20, 20]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0047 - binocular-hinge-octagon.ldr` | result | Assembled eight-faced column with studs facing outward. | `"on": {"socket_at": [30, 20, 20]}`; 1 underside fits a host |
| `0047 - binocular-octagon-exploded.ldr` | exploded view | Caps pulled apart and the face panels spread in a spiral. | – |

Source: [brick.camp 0047](https://brick.camp/entry/hinge-tops-on-binoculars-octagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0047",
 "title": "Octagonal column of hinge plates held in binoculars",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small eight-sided column with studs on every face. Two 1 x 1 bricks with side studs, one upside down, each carry four minifig binoculars with upright lenses. Eight 1 x 2 hinge tops stand vertically between them, their hinge ends seated in the binocular lens holes, forming an octagon with studs outward.",
 "aliases": ["technique:0047"],
 "families": ["technique", "rings"],
 "subjects": ["octagonal column", "small round core with studs", "eight sided drum", "rocket or engine body", "lantern or pillar", "studs facing all directions", "45 degree faces"],
 "techniques": ["stud tilt 45", "stud tilt 90", "stud tilt 135", "stud tilt 180", "polygon 8"],
 "key_parts": ["30162", "3938", "4733"],
 "section": "0047 - binocular-hinge-octagon.ldr",
 "model": "examples/techniques/0047-binocular-hinge-octagon/model.mpd",
 "model_sha256": "1cde460148559355be849826016eab35e0b771223b91b8d3a9f71b3d4deebed1",
 "parts_digest": "7ace5fedab839d4f",
 "preview": "examples/techniques/0047-binocular-hinge-octagon/image.png",
 "source": "https://brick.camp/entry/hinge-tops-on-binoculars-octagon/"
}]
```

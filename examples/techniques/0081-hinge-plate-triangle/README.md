# Triangle of hinge plates with studs on three sides

![Triangle of hinge plates with studs on three sides](image.png)

- **Need:** A triangular core with studs facing three directions 120 degrees apart
- **How it works:** Each side is a two-finger hinge plate stacked on a three-finger hinge plate. The fingers of neighbouring sides interleave at the three corners and are bent to 60 degrees, closing an equilateral triangle.
- **Numbers:** 3 sides, stud directions 120 degrees apart. About 4 studs wide, 1 stud deep, 9 plates (72) high.
- **Key parts:** 4276b two-finger hinge plate, outer layer with two studs on each side; 4275b three-finger hinge plate, inner layer of each side
- **Mount:** Two studs free on each of the three outer faces: up, down-right and down-left. Attach by any one side.
- **Adapt:** Add plates on the faces or repeat along the depth; all three sides must stay equal for 60 degree corners.

## Place it

```json
"assets": ["../../examples/techniques/0081-hinge-plate-triangle/model.mpd"]

{"id": "hinge-plate-triangle", "ref": "0081.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [12.8, 1, 0]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0081.ldr` | result | Point-down triangle of three doubled hinge sides. | `"under": {"stud_at": [12.8, 1, 0]}`; 2 studs fit a host; other parts reach 1.4 LDU past it, so join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0081](https://brick.camp/entry/hinge-1x2-triangle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0081",
 "title": "Triangle of hinge plates with studs on three sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A triangular core with studs facing three directions 120 degrees apart. Each side is a two-finger hinge plate stacked on a three-finger hinge plate. The fingers of neighbouring sides interleave at the three corners and are bent to 60 degrees, closing an equilateral triangle.",
 "aliases": ["technique:0081"],
 "families": ["technique", "rings"],
 "subjects": ["triangular column", "three sided core", "studs at 120 degrees", "triangle shaped roof truss", "tri-wing centre", "triangular prism", "angled walls 60 degrees", "three way mount"],
 "techniques": ["stud tilt 120", "polygon 3"],
 "key_parts": ["4275b", "4276b"],
 "section": "0081.ldr",
 "model": "examples/techniques/0081-hinge-plate-triangle/model.mpd",
 "model_sha256": "8ac30eb16a77fd156bcec4474ad722847a9b5b65adb80ee1641e7765d3766f4a",
 "parts_digest": "eb0e5c154ad9155a",
 "preview": "examples/techniques/0081-hinge-plate-triangle/image.png",
 "source": "https://brick.camp/entry/hinge-1x2-triangle/"
}]
```

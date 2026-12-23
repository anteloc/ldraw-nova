# Triangle from three 1 x 6 hinge plates

![Triangle from three 1 x 6 hinge plates](image.png)

- **Need:** a large open triangle frame with 60 degree corners
- **How it works:** Three 1 x 6 hinge plates, each with two fingers at one end and three at the other, interlock finger to finger into a closed loop. Each corner hinge is set so the three plates make an equilateral triangle.
- **Numbers:** 3 sides, 60 degree corners, plates turned 120 degrees apart with studs outward; 6 studs per side; 8 studs wide, 18 plates high, 1 stud deep.
- **Key parts:** 4504 1 x 6 hinge plate with interlocking fingers on both ends, one side of the triangle
- **Mount:** All 18 studs face outward on three sides; the undersides face into the opening. Stands in a vertical plane with a flat top side and a point down.
- **Adapt:** Repeat along the depth for a prism, or build two or more plates onto each side. Keep all three sides equal for 60 degrees.
- **Care:** No joint is recorded between the fingers. The corner angle is not locked; parts built on the sides must hold it.

## Place it

```json
"assets": ["../../examples/techniques/0096-hinge-plate-triangle/model.mpd"]

{"id": "hinge-plate-triangle", "ref": "0096.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-20, 24, 0]}}
```

Its colours: 14 Yellow. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0096.ldr` | result | equilateral triangle of three hinge plates, studs facing outward | `"under": {"stud_at": [-20, 24, 0]}`; 6 studs fit a host; other parts reach 1.2 LDU past it, so join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0096](https://brick.camp/entry/hinge-1x6-triangle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0096",
 "title": "Triangle from three 1 x 6 hinge plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large open triangle frame with 60 degree corners. Three 1 x 6 hinge plates, each with two fingers at one end and three at the other, interlock finger to finger into a closed loop. Each corner hinge is set so the three plates make an equilateral triangle.",
 "aliases": ["technique:0096"],
 "families": ["technique", "rings"],
 "subjects": ["big triangle frame", "equilateral triangle", "60 degree hinge", "triangular window", "pyramid side outline", "triangle truss", "inverted triangle sign"],
 "techniques": ["stud tilt 120", "polygon 3"],
 "key_parts": ["4504"],
 "section": "0096.ldr",
 "model": "examples/techniques/0096-hinge-plate-triangle/model.mpd",
 "model_sha256": "5d7b8865cd1fb75f8ed47f688d151a836fab5fca32a1d50d755a8648db6dbe6a",
 "parts_digest": "4bc4028f225afe97",
 "preview": "examples/techniques/0096-hinge-plate-triangle/image.png",
 "source": "https://brick.camp/entry/hinge-1x6-triangle/"
}]
```

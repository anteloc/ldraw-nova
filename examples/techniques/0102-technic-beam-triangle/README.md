# Technic beam triangle with tightened corners

![Technic beam triangle with tightened corners](image.png)

- **Need:** A rigid equilateral triangle frame made of Technic beams
- **How it works:** Three 5-long beams lie in one plane as the sides of a triangle. At each corner, on both faces, a short half liftarm ties the two end holes and a longer one ties the two next holes, with notched axles through both, so the corner is fixed at 60 degrees.
- **Numbers:** 3 sides, 60 degree corners; corner link hole spacing 20 and 40 LDU; virtual triangle side 120 LDU (6 studs); thickness 40 LDU (beam 20 plus a half liftarm 10 on each face); centre to side axis 34.6 LDU.
- **Key parts:** 32316 5-long beam forming one side; 41677 1x2 half liftarm joining the end holes of two sides; 6632 1x3 half liftarm joining the second holes of two sides; 32062 notched axle 2 passing through beam and link
- **Mount:** The frame lies in the X-Y plane with holes along Z; one side is vertical and the opposite corner points to +X. The middle hole of each side beam and of each long link is free for pins.
- **Adapt:** Use longer beams for a bigger triangle, keeping the corner links and their 20 and 40 LDU hole spacing; repeat corners to make hexagons or trusses.

## Place it

```json
"assets": ["../../examples/techniques/0102-technic-beam-triangle/model.mpd"]

{"id": "technic-beam-triangle", "ref": "0102.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 4 Red, 14 Yellow, 25 Orange, 71 Light_Bluish_Grey. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0102.ldr` | result | Equilateral triangle of three Technic beams with doubled corner links | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0102](https://brick.camp/entry/technic-beam-triangle-with-tightened-corners/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0102",
 "title": "Technic beam triangle with tightened corners",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A rigid equilateral triangle frame made of Technic beams. Three 5-long beams lie in one plane as the sides of a triangle. At each corner, on both faces, a short half liftarm ties the two end holes and a longer one ties the two next holes, with notched axles through both, so the corner is fixed at 60 degrees.",
 "aliases": ["technique:0102"],
 "families": ["technique", "rings"],
 "subjects": ["rigid triangle frame", "Technic triangular brace", "60 degree angle with beams", "truss unit for a crane or bridge", "equilateral triangle from liftarms", "lock beams at an angle", "triangular structure for roof or tower"],
 "techniques": ["polygon 3"],
 "key_parts": ["32062", "32316", "41677", "6632"],
 "section": "0102.ldr",
 "model": "examples/techniques/0102-technic-beam-triangle/model.mpd",
 "model_sha256": "48ae00518737e10a3a3c3110102a7f47fef88831f06622b419ae0df94eaa1b95",
 "parts_digest": "362f2d81ae8d6f01",
 "preview": "examples/techniques/0102-technic-beam-triangle/image.png",
 "source": "https://brick.camp/entry/technic-beam-triangle-with-tightened-corners/"
}]
```

# Small triangle from three swivel hinge plates

![Small triangle from three swivel hinge plates](image.png)

- **Need:** small equilateral triangle frame with studs on top
- **How it works:** Three 1 x 4 swivel hinge plates are each turned so their two halves run along two sides of a triangle. The halves of different hinges stack at different heights, and a 1 x 2 plate fills the third layer of each side, so all corners close at 60 degrees.
- **Numbers:** 3 sides, 60 degree corners, halves of each hinge turned 120 degrees from each other. Hinge pivots form a triangle of side 40 LDU. Height 3 plates (24 LDU). Outline about 4 x 4 studs.
- **Key parts:** 2429 hinge plate base half forming part of one side; 2430 hinge plate top half forming part of the next side; 3023a 1 x 2 plate filling the remaining layer on each side
- **Mount:** Two studs on each of the three sides face up; the undersides of the bottom layer are free to seat on studs, though only one side can line up with a square grid.
- **Adapt:** Stack more triangles for a taller three-sided column. Keep the 40 LDU between pivots and give every side the same three layers.

## Place it

```json
"assets": ["../../examples/techniques/0209-hinge-triangle/model.mpd"]

{"id": "hinge-triangle", "ref": "0209.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [5.372, 8, -45.979], "roll": 30.0}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0209.ldr` | result | Closed three-sided frame, three plates high. | `"on": {"socket_at": [5.372, 8, -45.979], "roll": 30.0}`; 2 undersides fit a host; keep X -10 to 55, Z -32 to 48 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0209](https://brick.camp/entry/small-hinge-swivel-triangle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0209",
 "title": "Small triangle from three swivel hinge plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small equilateral triangle frame with studs on top. Three 1 x 4 swivel hinge plates are each turned so their two halves run along two sides of a triangle. The halves of different hinges stack at different heights, and a 1 x 2 plate fills the third layer of each side, so all corners close at 60 degrees.",
 "aliases": ["technique:0209"],
 "families": ["technique", "rings"],
 "subjects": ["triangle shape", "three sided ring", "60 degree angle", "triangular tower", "triangle window frame", "hexagon building block", "swivel hinge polygon"],
 "techniques": ["stud turn 60", "polygon 3"],
 "key_parts": ["2429", "2430", "3023a"],
 "section": "0209.ldr",
 "model": "examples/techniques/0209-hinge-triangle/model.mpd",
 "model_sha256": "35ff0e7d72bf919263467e4cd65cb702e02d07b81ef3851521e1347408d16eb5",
 "parts_digest": "559109294e15d7f7",
 "preview": "examples/techniques/0209-hinge-triangle/image.png",
 "source": "https://brick.camp/entry/small-hinge-swivel-triangle/"
}]
```

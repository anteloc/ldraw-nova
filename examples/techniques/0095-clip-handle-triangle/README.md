# Triangle of clip plates and bar plates

![Triangle of clip plates and bar plates](image.png)

- **Need:** a small triangle with sides at exactly 60 degrees
- **How it works:** Each side is a 1 x 2 plate with clips sitting on the studs of a 1 x 2 plate with handle. At each corner the clips of one side grip the bar of the next, and the hinge turns until the sides stand 60 degrees apart.
- **Numbers:** 3 sides, 60 degree corners, studs of the sides 120 degrees apart; 6 parts, 2 per side; about 3 studs x 2 studs x 7 plates.
- **Key parts:** 60470a plate with two horizontal clips, inner layer of each side, grips the neighbour's bar; 48336 plate with handle, outer layer of each side, offers the bar
- **Mount:** The outer face of each side is the underside of a handle plate, so any side can be pushed onto studs. Clip plate studs point into the hollow middle.
- **Adapt:** Repeat triangles side by side along the 2 stud depth for a prism or ridge. Longer sides need longer clip and bar parts while keeping 60 degrees.
- **Care:** Positions are rounded, so the checks recognise only some of its clips and studs as joints.

## Place it

```json
"assets": ["../../examples/techniques/0095-clip-handle-triangle/model.mpd"]

{"id": "clip-handle-triangle", "ref": "0095 - clip-triangle.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-14.08, -31.952, -40.159], "socket_axis": [0.749999, -0.370891, -0.547667], "roll": 39.9}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0095 - clip-triangle.ldr` | result | the triangle of three clip-and-handle sides seen at an angle | `"on": {"socket_at": [-14.08, -31.952, -40.159], "socket_axis": [0.749999, -0.370891, -0.547667], "roll": 39.9}`; 2 undersides fit a host; other parts reach 1.4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0095 - clip-triangle-side.ldr` | other view | the same triangle seen straight from the side, showing the 60 degree shape | – |

Source: [brick.camp 0095](https://brick.camp/entry/clip-handle-triangle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0095",
 "title": "Triangle of clip plates and bar plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small triangle with sides at exactly 60 degrees. Each side is a 1 x 2 plate with clips sitting on the studs of a 1 x 2 plate with handle. At each corner the clips of one side grip the bar of the next, and the hinge turns until the sides stand 60 degrees apart.",
 "aliases": ["technique:0095"],
 "families": ["technique", "rings"],
 "subjects": ["triangle shape", "60 degree angle", "triangular prism", "tiny roof frame", "three sided ring", "hinged triangle with clips", "pointed gable small"],
 "techniques": ["stud tilt 120", "polygon 3"],
 "key_parts": ["48336", "60470a"],
 "section": "0095 - clip-triangle.ldr",
 "model": "examples/techniques/0095-clip-handle-triangle/model.mpd",
 "model_sha256": "40ced8d88c223dc46816409ddff748e083113bc20a562b53b99b80accdaf8fe8",
 "parts_digest": "a4479745655d60ae",
 "preview": "examples/techniques/0095-clip-handle-triangle/image.png",
 "source": "https://brick.camp/entry/clip-handle-triangle/"
}]
```

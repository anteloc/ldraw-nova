# Small triangle closed with clips and handles

![Small triangle closed with clips and handles](image.png)

- **Need:** An equilateral triangle outline with layered inner faces
- **How it works:** Three identical strips stand on edge with studs facing inward. The handle plate at one end of each strip snaps into the clip plate of the next, and closing the loop holds 60 degree corners; a jumper and tiles layer the inner faces.
- **Numbers:** 3 sides turned 120 degrees to each other, corners 60 degrees; about 120 x 100 LDU (6 x 5 studs); 20 LDU (1 stud) tall.
- **Key parts:** 60478 1x2 plate with end handle, one half of each corner; 92280 1x2 plate with clip, the other half; 3794b jumper bridging the two plates; 3070b 1x1 tile filling the second layer; 3069b 1x2 tile centred on the inner face; 54200 two small slopes back to back filling the middle
- **Mount:** The triangle lies flat with the strips' undersides facing outward, so the outer faces offer sockets; the inner studs are mostly covered.
- **Adapt:** For longer sides lengthen both base plates and the layers over them equally on all three strips; keep the handle-to-clip corners.
- **Care:** The 1x2 tile hangs on the one stud of the jumper, slid 8 LDU to the middle. The two centre slopes are not attached to anything.

## Place it

```json
"assets": ["../../examples/techniques/0247-clip-hinge-triangle/model.mpd"]

{"id": "clip-hinge-triangle", "ref": "0247.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [2.222, -10, -33.491], "socket_axis": "-Z"}}
```

Its colours: 0 Black, 71 Light_Bluish_Grey, 15 White. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0247.ldr` | result | Triangle of three clipped strips with a dark filling in the middle. | `"on": {"socket_at": [2.222, -10, -33.491], "socket_axis": "-Z"}`; 4 undersides fit a host; other parts reach 4.6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0247 - edge.ldr` | segment | One side: handle plate, clip plate, jumper and tiles. | `"on": {"socket_at": [2, 0, 0]}`; 4 undersides fit a host; keep X -50 to 46, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0247](https://brick.camp/entry/clipped-cheese-triangle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0247",
 "title": "Small triangle closed with clips and handles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "An equilateral triangle outline with layered inner faces. Three identical strips stand on edge with studs facing inward. The handle plate at one end of each strip snaps into the clip plate of the next, and closing the loop holds 60 degree corners; a jumper and tiles layer the inner faces.",
 "aliases": ["technique:0247"],
 "families": ["technique", "rings"],
 "subjects": ["triangle shape", "equilateral triangle", "60 degree corners", "three sided frame", "warning sign", "piece of a hexagon", "clip and handle triangle"],
 "techniques": ["stud tilt 120", "polygon 3"],
 "key_parts": ["3069b", "3070b", "3794b", "54200", "60478", "92280"],
 "section": "0247.ldr",
 "model": "examples/techniques/0247-clip-hinge-triangle/model.mpd",
 "model_sha256": "5bc81337437f11704cb30c9aed779b1cae2d964ba1a517ed3524a77b44f9783a",
 "parts_digest": "a8fe13fb9a3b6d60",
 "preview": "examples/techniques/0247-clip-hinge-triangle/image.png",
 "source": "https://brick.camp/entry/clipped-cheese-triangle/"
}]
```

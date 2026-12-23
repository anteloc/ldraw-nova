# Pin Technic bricks into a rigid 45-degree octagon

![Pin Technic bricks into a rigid 45-degree octagon](image.png)

- **Need:** I want a strong octagon frame or 135-degree corner
- **How it works:** Each side is a 1x6 Technic brick with a 1x2 two-hole brick on the studs at each end, and neighbouring sides overlap in alternate layers, joined by two pins per corner: one through the 1x6 end holes, one through the 1x2 holes. The pin pair is offset 10 LDU sideways and 24 up, about 22.5 degrees from vertical, so mirroring it between two sides gives a 45 degree turn.
- **Numbers:** 8 sides, 45 deg turns (135 deg interior). Pin to pin along a side: inner 80 LDU, outer 100 LDU. Centre to inner pins about 96.6 LDU, to outer pins about 120.7. Layers offset about 20 LDU along the axis. Overall about 14 x 14 x 2 studs. 5 parts per side.
- **Key parts:** 3894 Technic brick 1x6: inner face of each side; 32000 Technic brick 1x2 with 2 holes: stacked at both ends, gives the second pin hole; 4459 Technic friction pin joining adjacent sides
- **Mount:** Outer studs on the 1x2 bricks and 2 free studs between them point radially out; the three middle holes of each 1x6 are free for pins or axles. In the model the ring stands in the x-y plane (axis z); rotate it to lay it flat.
- **Adapt:** Lengthen the sides with longer Technic bricks, keeping the same corner. Use the corner alone for a single 135 degree turn.

## Place it

```json
"assets": ["../../examples/techniques/0120-technic-octagon/model.mpd"]

{"id": "technic-octagon", "ref": "0120 - octagon-ring.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [10, 0, 15]}}
```

Its colours: 25 Orange, 0 Black, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0120 - octagon-ring.ldr` | result | Eight 5-line sides in order; alternate sides sit in two depth layers. | `"under": {"stud_at": [10, 0, 15]}`; 4 studs fit a host; other parts reach 4.7 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0120 - single-side-other-view.ldr` | segment | One assembled side with its two pins, tilted in the ring centre to show it in 3D. | `"on": {"socket_at": [20.985, 138.314, -15.136], "socket_axis": [-0.5, 0.707107, -0.5], "roll": 45.0}`; 6 undersides fit a host |

Source: [brick.camp 0120](https://brick.camp/entry/technic-brick-octagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0120",
 "title": "Pin Technic bricks into a rigid 45-degree octagon",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a strong octagon frame or 135-degree corner. Each side is a 1x6 Technic brick with a 1x2 two-hole brick on the studs at each end, and neighbouring sides overlap in alternate layers, joined by two pins per corner: one through the 1x6 end holes, one through the 1x2 holes. The pin pair is offset 10 LDU sideways and 24 up, about 22.5 degrees from vertical, so mirroring it between two sides gives a 45 degree turn.",
 "aliases": ["technique:0120"],
 "families": ["technique", "rings"],
 "subjects": ["octagon", "135 degree corner", "45 degree frame", "technic brick angle", "pinned polygon", "8 sided ring", "ship hull corner", "eight-sided frame", "Technic wheel frame"],
 "techniques": ["stud tilt 45", "polygon 8"],
 "key_parts": ["32000", "3894", "4459"],
 "section": "0120 - octagon-ring.ldr",
 "model": "examples/techniques/0120-technic-octagon/model.mpd",
 "model_sha256": "8c729ae56fa7a54e61860522844555ece26e7893bbde6ea8951f5349cbf18b3d",
 "parts_digest": "e1f54989ff346c4e",
 "preview": "examples/techniques/0120-technic-octagon/image.png",
 "source": "https://brick.camp/entry/technic-brick-octagon/"
}]
```

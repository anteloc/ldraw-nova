# 16-sided circular ring of angle connectors

![16-sided circular ring of angle connectors](image.png)

- **Need:** Large thin circle or hoop from Technic angle connectors
- **How it works:** Sixteen 157.5 degree connectors are chained arm to arm with short 2L axles (not drawn). Each corner bends the line by 22.5 degrees, so sixteen close into a near circle.
- **Numbers:** 16 sides, 157.5 degree corners, 22.5 degree turn each; hub pitch 60 LDU; hub centres about 308 LDU across (about 17 studs outside); 20 LDU thick.
- **Key parts:** 32016 ring corner marked 3; its two arms make half of each neighbouring side
- **Mount:** Lies flat, one stud thick. Each corner has an open round hub hole, facing up and down, free for a pin or axle into the model.
- **Adapt:** Add equal straight pieces between corners to enlarge it, keeping 16 corners. A half or quarter of the chain makes a 180 or 90 degree arch.
- **Care:** The short 2L axles (32062) that join the arms are not in the model: add one at each joint. The author warns of a rounded value for this ring; treat quoted sizes as approximate.

## Place it

```json
"assets": ["../../examples/techniques/0133-sixteen-sided-ring/model.mpd"]

{"id": "sixteen-sided-ring", "ref": "0133 - sixteen-sided-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0133 - sixteen-sided-ring.ldr` | result | Closed 16-sided hoop in alternating colours. | see Mount: no free stud or underside that a host can reach |
| `32016.dat` | aid | Single connector turned to show its shape; not part of the ring. | a part: `part 32016` lists its studs and undersides |

Source: [brick.camp 0133](https://brick.camp/entry/technic-axle-pin-connector-type3-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0133",
 "title": "16-sided circular ring of angle connectors",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Large thin circle or hoop from Technic angle connectors. Sixteen 157.5 degree connectors are chained arm to arm with short 2L axles (not drawn). Each corner bends the line by 22.5 degrees, so sixteen close into a near circle.",
 "aliases": ["technique:0133"],
 "families": ["technique", "rings"],
 "subjects": ["large circle outline", "thin round hoop", "big wheel rim", "ferris wheel frame", "porthole or round window frame", "circular arch", "16 sided polygon ring", "stargate portal ring"],
 "techniques": ["axle tilt 23", "axle tilt 45", "axle tilt 68", "axle tilt 90", "polygon 16", "circle"],
 "key_parts": ["32016"],
 "section": "0133 - sixteen-sided-ring.ldr",
 "model": "examples/techniques/0133-sixteen-sided-ring/model.mpd",
 "model_sha256": "4eb4b0fcdf06546a3a323e35ad2096c1f16b4e092f2404adfa9f0703f4a9fb64",
 "parts_digest": "84b73e5aec7916cd",
 "preview": "examples/techniques/0133-sixteen-sided-ring/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-type3-ring/"
}]
```

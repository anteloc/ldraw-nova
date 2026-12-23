# Interlocked cube of axles and cross blocks

![Interlocked cube of axles and cross blocks](image.png)

- **Need:** small rigid open cube or three-way knot from Technic parts
- **How it works:** Each of three square frames is two axle/pin/axle cross blocks joined by two length-3 axles in their end holes. The frames stand in three perpendicular planes, and each frame's axles pass through the middle pin holes of the next frame's blocks, so all three lock together.
- **Numbers:** Overall 60 x 60 x 60 LDU (3 studs). Each frame has 40 LDU between hole centres. Three frames at 90 degrees; 12 parts.
- **Key parts:** 32184 1x3 cross block: axle holes at the ends, pin hole in the middle; 4519 length-3 axle joining two blocks and running through another frame's pin hole
- **Mount:** Axle ends sit flush in cross holes on all six faces; a longer axle there could mount it. No studs.
- **Adapt:** Longer axles on one pair of faces can attach it to other Technic parts. Keep the three frames perpendicular and the 40 LDU hole spacing.
- **Care:** The frames pass through each other, so the axles must be inserted while the pieces are being interwoven.

## Place it

```json
"assets": ["../../examples/techniques/0167-interlocked-axle-cube/model.mpd"]

{"id": "interlocked-axle-cube", "ref": "0167.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 7 Light_Grey, 0 Black. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0167.ldr` | result | Three interlocked square frames forming a small open cube. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0167](https://brick.camp/entry/technic-axle-pin-axle-connector-3L-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0167",
 "title": "Interlocked cube of axles and cross blocks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small rigid open cube or three-way knot from Technic parts. Each of three square frames is two axle/pin/axle cross blocks joined by two length-3 axles in their end holes. The frames stand in three perpendicular planes, and each frame's axles pass through the middle pin holes of the next frame's blocks, so all three lock together.",
 "aliases": ["technique:0167"],
 "families": ["technique", "solids"],
 "subjects": ["technic cube", "interlocking puzzle knot", "three axis joint", "gyroscope or space core", "open frame box", "borromean frames", "3x3x3 ball of connectors", "decorative crate or orb"],
 "techniques": ["polyhedron 6"],
 "key_parts": ["32184", "4519"],
 "section": "0167.ldr",
 "model": "examples/techniques/0167-interlocked-axle-cube/model.mpd",
 "model_sha256": "22e0bd8405da2d085495ea1691001cabdec988e7fae30205997b85cbe622ced8",
 "parts_digest": "e0c923e98f607a3a",
 "preview": "examples/techniques/0167-interlocked-axle-cube/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-axle-connector-3L-cube/"
}]
```

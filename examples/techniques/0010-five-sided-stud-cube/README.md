# Small cube with studs on five sides

![Small cube with studs on five sides](image.png)

- **Need:** I want a small cube with flush studs on top and sides
- **How it works:** Four 4595 parts stand on a 2x2 plate, one per stud, turned in a pinwheel so their side studs face out. A 2x2 plate goes on each of the four sides and one on top, leaving a gap between the cube body and the base plate.
- **Numbers:** Studs tilted 90 and 180 deg. Cube body 56 x 56 LDU, 48 LDU tall; overall 72 LDU (3 bricks) with the base plate 16 LDU below the body. 10 parts.
- **Key parts:** 4595 upright core post with side studs and a lower stem; 3022 2x2 plates: base, four side faces and top
- **Mount:** Five faces offer 2x2 studs; the base plate underside (-Y is up) takes four studs of the model below.
- **Adapt:** The face plates can be replaced by tiles or detail. Keep the pinwheel turn of the four posts.
- **Care:** The face plates are 40 LDU wide on a 56 LDU body, so the corners have small notches.

## Place it

```json
"assets": ["../../examples/techniques/0010-five-sided-stud-cube/model.mpd"]

{"id": "five-sided-stud-cube", "ref": "0010 - stud-cube.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [130.48, 60, 117.152]}}
```

Its colours: 4 Red, 25 Orange, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0010 - stud-cube.ldr` | result | Complete cube: base plate, four posts and five face plates. | `"on": {"socket_at": [130.48, 60, 117.152]}`; 4 undersides fit a host |
| `0010 - core-partial.ldr` | aid | Base plate with three of the four posts, showing the core. | – |

Source: [brick.camp 0010](https://brick.camp/entry/brick-camera-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0010",
 "title": "Small cube with studs on five sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a small cube with flush studs on top and sides. Four 4595 parts stand on a 2x2 plate, one per stud, turned in a pinwheel so their side studs face out. A 2x2 plate goes on each of the four sides and one on top, leaving a gap between the cube body and the base plate.",
 "aliases": ["technique:0010"],
 "families": ["technique", "solids"],
 "subjects": ["cube with studs on all sides", "five sided SNOT core", "dice shape", "camera or sensor head", "small box with studded faces", "flush SNOT four sides", "lamp post head", "block with studs every direction"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["3022", "4595"],
 "section": "0010 - stud-cube.ldr",
 "model": "examples/techniques/0010-five-sided-stud-cube/model.mpd",
 "model_sha256": "805a18d452d49ee45a5f8e3537584d0d26b10f45c8f78664e6c7962c607d7874",
 "parts_digest": "660f860b562aeb4f",
 "preview": "examples/techniques/0010-five-sided-stud-cube/image.png",
 "source": "https://brick.camp/entry/brick-camera-cube/"
}]
```

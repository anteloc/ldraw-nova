# Join two bricks underside to underside with axles

![Join two bricks underside to underside with axles](image.png)

- **Need:** bricks joined bottom to bottom with studs up and down
- **How it works:** Two short notched Technic axles are pushed into the outer underside tubes of a 2x4 brick. A second 2x4 brick, upside down, is pushed onto their free ends, giving studs on the top and the bottom.
- **Numbers:** Studs tilted 180 degrees. Closed height 48 LDU (2 bricks), 80 x 40 LDU (4 x 2 studs). Axles 40 LDU long at x = -20 and +20, half in each brick.
- **Key parts:** 32062 2-long notched axle acting as a dowel in the underside tubes; 3001 2x4 bricks whose tubes receive the axles
- **Mount:** Studs are free on top and bottom; build in both directions.
- **Adapt:** Works with any brick wider than 1 stud, which has underside tubes; keep the axles in matching tubes and the bricks touching.
- **Care:** Not for 1xN bricks. The finished pair is drawn without its two axles: add them, as the exploded view shows.

## Place it

```json
"assets": ["../../examples/techniques/0024-axle-inverted-bricks/model.mpd"]

{"id": "axle-inverted-bricks", "ref": "0024 - axle-inverted-bricks.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [70, -24, 60]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0024 - axle-inverted-bricks.ldr` | result | Two 2x4 bricks closed bottom to bottom; the axles are not included in these lines. | `"under": {"stud_at": [70, -24, 60]}`; 8 studs fit a host |
| `0024 - axle-inverted-bricks-exploded.ldr` | exploded view | Upper brick lifted to show two axles standing in the lower brick's tubes. | – |

Source: [brick.camp 0024](https://brick.camp/entry/technic-axle-in-brick-tube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0024",
 "title": "Join two bricks underside to underside with axles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "bricks joined bottom to bottom with studs up and down. Two short notched Technic axles are pushed into the outer underside tubes of a 2x4 brick. A second 2x4 brick, upside down, is pushed onto their free ends, giving studs on the top and the bottom.",
 "aliases": ["technique:0024"],
 "families": ["technique", "directions"],
 "subjects": ["studs on top and bottom", "bricks back to back", "build downwards", "upside down bricks joined", "invert building direction", "hidden dowel between bricks", "double ended block", "reverse studs in thick wall"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3001", "32062"],
 "section": "0024 - axle-inverted-bricks.ldr",
 "model": "examples/techniques/0024-axle-inverted-bricks/model.mpd",
 "model_sha256": "0e570613fc96e821d79396a0e9152c35c37fcf6156993ac33e6a791c9341f48d",
 "parts_digest": "db391fb488699d7d",
 "preview": "examples/techniques/0024-axle-inverted-bricks/image.png",
 "source": "https://brick.camp/entry/technic-axle-in-brick-tube/"
}]
```

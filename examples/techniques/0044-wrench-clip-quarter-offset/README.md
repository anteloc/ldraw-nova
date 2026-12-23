# Quarter-plate offset using a wrench held in a clip tile

![Quarter-plate offset using a wrench held in a clip tile](image.png)

- **Need:** raise a plate 2 LDU above its neighbour
- **How it works:** A minifig wrench lies with its handle clipped in a 1 x 1 clip tile and its socket head around the stud of a 1 x 1 plate. The wrench holds the plate beside the tile with the plate 2 LDU higher.
- **Numbers:** Plate is 2 LDU (a quarter plate) higher than the tile; plate and tile centres 20 LDU apart; assembly 1 stud wide, about 3 studs long, 2 plates high.
- **Key parts:** 55300 wrench: bar in the clip, head around the plate stud; 2555 1 x 1 tile with clip, the lower reference; 3024 1 x 1 plate that ends up raised by 2 LDU
- **Mount:** Undersides of the plate and tile are free but at levels 2 LDU apart; studs up. The wrench covers the plate's stud.
- **Adapt:** Use it where a detail needs a 2 LDU step; the 20 LDU spacing of plate and tile must stay.
- **Care:** The plate and tile cannot both sit flat on the same surface.

## Place it

```json
"assets": ["../../examples/techniques/0044-wrench-clip-quarter-offset/model.mpd"]

{"id": "wrench-clip-quarter-offset", "ref": "0044 - wrench-clip-quarter-offset.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, -4.5, -5.5]}}
```

Its colours: 72 Dark_Bluish_Grey, 14 Yellow, 25 Orange. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0044 - wrench-clip-quarter-offset.ldr` | result | Wrench clipped to the tile and ringing the plate's stud. | `"on": {"socket_at": [0, -4.5, -5.5]}`; 1 underside fits a host; keep X -10 to 10, Z -30 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0044 - wrench-clip-exploded.ldr` | exploded view | Wrench lifted above the plate and clip tile. | – |

Source: [brick.camp 0044](https://brick.camp/entry/wrench-clipped-offset/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0044",
 "title": "Quarter-plate offset using a wrench held in a clip tile",
 "kind": "technique",
 "scope": "construction",
 "lesson": "raise a plate 2 LDU above its neighbour. A minifig wrench lies with its handle clipped in a 1 x 1 clip tile and its socket head around the stud of a 1 x 1 plate. The wrench holds the plate beside the tile with the plate 2 LDU higher.",
 "aliases": ["technique:0044"],
 "families": ["technique", "offsets"],
 "subjects": ["quarter plate offset", "very small height step", "raise a part 2 LDU", "slim fine adjustment", "tiny step detail", "wrench clip trick", "micro offset between plates"],
 "techniques": ["stud lift 2"],
 "key_parts": ["2555", "3024", "55300"],
 "section": "0044 - wrench-clip-quarter-offset.ldr",
 "model": "examples/techniques/0044-wrench-clip-quarter-offset/model.mpd",
 "model_sha256": "f7d1ab4d6683c65ecac3fec2612d437f3bd591023f2419c64fe0c2a9abda57af",
 "parts_digest": "75356b993f966d12",
 "preview": "examples/techniques/0044-wrench-clip-quarter-offset/image.png",
 "source": "https://brick.camp/entry/wrench-clipped-offset/"
}]
```

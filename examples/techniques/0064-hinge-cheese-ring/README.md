# 12 sided ring from hinge tops and cheese slopes

![12 sided ring from hinge tops and cheese slopes](image.png)

- **Need:** a small closed circle with 12 sides and angled slope faces
- **How it works:** Each unit is a 31 degree cheese slope, a 1 x 2 hinge base and a tilted 2 x 2 hinge top. The top, set at 30 degrees, carries the slope and base of the next unit on its studs, so twelve units close into a ring.
- **Numbers:** 12 units at 30 degrees; basic ring 36 parts, about 6 x 6 x 2 studs; larger version 6 parts per unit (72 parts) with 2 x 3 and 2 x 2 plates and two slopes, about 180 LDU across.
- **Key parts:** 6134 hinge top tilted 30 degrees, its studs carry the neighbouring unit; 3937 hinge base that pivots the top; 85984 cheese slope whose pitch matches the 30 degree step; 3021 2 x 3 plate spoke in the larger version; 3022 2 x 2 plate step in the larger version and holder in the exploded view
- **Mount:** The ring lies in a vertical plane with its axis along Z; its front and back faces have no free studs. Join through an added plate on one unit's underside or by replacing a slope.
- **Adapt:** Widen each spoke with plates and more slopes for a larger ring; keep 12 units and the 30 degree hinge setting.
- **Care:** Hinges are set to an exact angle by hand; a unit left unbent will stop the ring closing.

## Place it

```json
"assets": ["../../examples/techniques/0064-hinge-cheese-ring/model.mpd"]

{"id": "hinge-cheese-ring", "ref": "0064 - hinge-cheese-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 4 Red, 25 Orange, 125 Spud_Orange. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0064 - plated-cheese-ring.ldr` | variant | Larger 12 sided ring with stepped plates and two cheese slopes per unit. | see Mount: no free stud or underside that a host can reach |
| `0064 - cheese-ring-unit-apart.ldr` | exploded view | One unit pulled apart: clear 2 x 2 plate, slope, hinge base and top. | – |
| `0064 - hinge-cheese-ring.ldr` | result | Small 36 part ring of slopes and hinges only. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0064](https://brick.camp/entry/hinge-topbase-cheese-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0064",
 "title": "12 sided ring from hinge tops and cheese slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small closed circle with 12 sides and angled slope faces. Each unit is a 31 degree cheese slope, a 1 x 2 hinge base and a tilted 2 x 2 hinge top. The top, set at 30 degrees, carries the slope and base of the next unit on its studs, so twelve units close into a ring.",
 "aliases": ["technique:0064"],
 "families": ["technique", "rings"],
 "subjects": ["12 sided ring", "small circle with hinges", "gear or cog shape", "60 degree slope trick", "round window or porthole", "clock face ring", "wheel with slanted faces", "thruster nozzle circle"],
 "techniques": ["stud tilt 30", "polygon 12", "circle"],
 "key_parts": ["3021", "3022", "3937", "6134", "85984"],
 "section": "0064 - hinge-cheese-ring.ldr",
 "model": "examples/techniques/0064-hinge-cheese-ring/model.mpd",
 "model_sha256": "0565ed618ab45f41f17a01d1272a0837b4d22ce42b13804fda81d600eddcba93",
 "parts_digest": "d9e7f517edd5ad26",
 "preview": "examples/techniques/0064-hinge-cheese-ring/image.png",
 "source": "https://brick.camp/entry/hinge-topbase-cheese-ring/"
}]
```

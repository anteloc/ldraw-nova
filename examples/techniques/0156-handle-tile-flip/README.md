# Two handle tiles lock plates back to back

![Two handle tiles lock plates back to back](image.png)

- **Need:** turn building direction upside down in a tiny two-stud space
- **How it works:** Each half is a 1 x 2 handle tile on the studs of a 1 x 2 plate with two clips. The second half is turned upside down, and each tile's handle bar snaps into the clips of the other half's plate.
- **Numbers:** Studs turned 180 degrees. The two plate undersides are 42 LDU apart, one facing up and one down. The halves are offset 14 LDU front to back. 40 LDU long, 4 parts.
- **Key parts:** 2432 tile whose raised handle reaches across to the other plate; 60470b plate whose two clips grip the other half's handle
- **Mount:** No studs are left free. The lower plate's underside goes onto studs below; the upper plate's underside faces up and accepts studs that point down into it.
- **Adapt:** Keep each tile and clip plate pair and the 14 LDU front-to-back offset. Longer assemblies can repeat the pair side by side every 40 LDU.

## Place it

```json
"assets": ["../../examples/techniques/0156-handle-tile-flip/model.mpd"]

{"id": "handle-tile-flip", "ref": "0156.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0156.ldr` | result | Two identical plate and handle-tile halves, one upside down, clipped into each other. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0156](https://brick.camp/entry/tile-1x2-handles-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0156",
 "title": "Two handle tiles lock plates back to back",
 "kind": "technique",
 "scope": "construction",
 "lesson": "turn building direction upside down in a tiny two-stud space. Each half is a 1 x 2 handle tile on the studs of a 1 x 2 plate with two clips. The second half is turned upside down, and each tile's handle bar snaps into the clips of the other half's plate.",
 "aliases": ["technique:0156"],
 "families": ["technique", "directions"],
 "subjects": ["upside down building in small space", "flip studs 180 degrees", "studs facing down", "clip and handle snot", "off grid vertical spacing", "reverse build direction", "small clip lock", "offset connection between stud grids"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["2432", "60470b"],
 "section": "0156.ldr",
 "model": "examples/techniques/0156-handle-tile-flip/model.mpd",
 "model_sha256": "ed904ecea1c4c0899e28a2d3166a993628fdc0f897c98af1fc28770b9314f004",
 "parts_digest": "b34e80255943ce5b",
 "preview": "examples/techniques/0156-handle-tile-flip/image.png",
 "source": "https://brick.camp/entry/tile-1x2-handles-snot/"
}]
```

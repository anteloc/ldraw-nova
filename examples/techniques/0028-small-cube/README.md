# Small cube with anti-studs on all six faces

![Small cube with anti-studs on all six faces](image.png)

- **Need:** I want a 7-plate cube smooth of studs that accepts studs on every face
- **How it works:** A 2x2 tile stands as a central web, its edges gripped in the 8 LDU gap between the stud rows of four 2x2 plates forming bottom, top and two sides. All plate studs point inward. Four 1x2x1 panels fill the front and back faces with their undersides outward.
- **Numbers:** Studs tilted 90 and 180 deg. 6 faces. Cube 56 x 56 x 56 LDU (7 x 7 x 7 plates). Tile 40 x 40 x 8 LDU at the centre; plate inner faces 20 LDU from centre. 9 parts.
- **Key parts:** 3068b central 2x2 tile, the web held between stud rows; 3022 2x2 plates forming four faces, studs inward; 4865a 1x2x1 panels, two per remaining face, underside outward
- **Mount:** All six faces are undersides, so studs from the surrounding model can plug into any face. It has no outward studs. Any face can be down.
- **Adapt:** Use it as a connector block to reverse or turn stud direction: plates attach to it from all six directions.

## Place it

```json
"assets": ["../../examples/techniques/0028-small-cube/model.mpd"]

{"id": "small-cube", "ref": "0028 - cube-complete.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [46, 8, 50]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0028 - cube-complete.ldr` | result | Finished cube: four plates around the tile and four panels. | `"on": {"socket_at": [46, 8, 50]}`; 4 undersides fit a host |
| `0028 - cube-half-panelled.ldr` | exploded view | Build stage: bottom plate, one side plate, tile and three panels. | – |
| `0028 - cube-core.ldr` | segment | First stage: bottom plate and side plate gripping the upright tile. | `"on": {"socket_at": [-61, 8, -66]}`; 4 undersides fit a host |

Source: [brick.camp 0028](https://brick.camp/entry/toples-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0028",
 "title": "Small cube with anti-studs on all six faces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a 7-plate cube smooth of studs that accepts studs on every face. A 2x2 tile stands as a central web, its edges gripped in the 8 LDU gap between the stud rows of four 2x2 plates forming bottom, top and two sides. All plate studs point inward. Four 1x2x1 panels fill the front and back faces with their undersides outward.",
 "aliases": ["technique:0028"],
 "families": ["technique", "solids"],
 "subjects": ["cube", "studs inward", "anti-studs all sides", "omnidirectional core", "7 plate cube", "tile between studs", "ToPLES", "six-way connector", "dice", "smooth box", "cube without studs"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polyhedron 6"],
 "key_parts": ["3022", "3068b", "4865a"],
 "section": "0028 - cube-complete.ldr",
 "model": "examples/techniques/0028-small-cube/model.mpd",
 "model_sha256": "726d028b56801a048ba1b1beb6220f562353b9a21e525cc7337c18608a27a8db",
 "parts_digest": "6073b6b14c380a42",
 "preview": "examples/techniques/0028-small-cube/image.png",
 "source": "https://brick.camp/entry/toples-cube/"
}]
```

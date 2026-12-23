# Seven-plate cube with all studs turned inward

![Seven-plate cube with all studs turned inward](image.png)

- **Need:** a tiny cube with the same face on all six sides
- **How it works:** Six 2 x 2 plates form the faces with their studs pointing inward, so only undersides show. Two 1 x 2 x 1 panels, set in different directions, sit inside among the face studs and hold the faces.
- **Numbers:** 56 LDU (7 plates) each way; 8 parts; face plates 40 x 40 around a 40 LDU hollow, leaving an 8 x 8 LDU notch along every edge.
- **Key parts:** 3022 the six faces, studs inward; 4865a internal L-shaped panels that engage the face studs
- **Mount:** No studs face outward; the underside on each face can take a stud from the neighbouring model.
- **Adapt:** Recolour faces for dice or blocks; the 40 LDU inside and the two panels must stay.
- **Care:** No exact stud joint registers inside; the faces are held by the panels fitting among the studs.

## Place it

```json
"assets": ["../../examples/techniques/0203-panel-plate-cube/model.mpd"]

{"id": "panel-plate-cube", "ref": "0203 - cube.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [20, 41, 10]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0203 - cube.ldr` | result | Closed cube showing six plate undersides. | `"on": {"socket_at": [20, 41, 10]}`; 4 undersides fit a host |
| `0203 - open-cube.ldr` | other view | Same cube with three faces left off to show the panels inside. | – |

Source: [brick.camp 0203](https://brick.camp/entry/panel-1x2-plate-2x2-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0203",
 "title": "Seven-plate cube with all studs turned inward",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny cube with the same face on all six sides. Six 2 x 2 plates form the faces with their studs pointing inward, so only undersides show. Two 1 x 2 x 1 panels, set in different directions, sit inside among the face studs and hold the faces.",
 "aliases": ["technique:0203"],
 "families": ["technique", "solids"],
 "subjects": ["small cube", "die or dice", "perfect cube", "box with no studs", "toy block", "cube with all sides alike", "crate"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polyhedron 6"],
 "key_parts": ["3022", "4865a"],
 "section": "0203 - cube.ldr",
 "model": "examples/techniques/0203-panel-plate-cube/model.mpd",
 "model_sha256": "43060fb3d5ff07bd7b325ee064822e10977c46c11c769f08a6b45ef7bb323976",
 "parts_digest": "f1acd492b76e338f",
 "preview": "examples/techniques/0203-panel-plate-cube/image.png",
 "source": "https://brick.camp/entry/panel-1x2-plate-2x2-cube/"
}]
```

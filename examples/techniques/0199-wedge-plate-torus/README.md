# Torus ring from 144 radial wedge plates

![Torus ring from 144 radial wedge plates](image.png)

- **Need:** a large round doughnut ring, tyre or tube with a hole
- **How it works:** 3 x 6 plates without corners stand radially around a horizontal axis like fan blades, 48 black pairs side by side along the axis. The studs of each plate sit in the underside of the next. A white plate, running across both, fills each outer wedge-shaped gap, and the clipped corners of the plate outline round off the tube.
- **Numbers:** 48 segments of 3 plates, 144 parts, one segment every 7.5 degrees. About 18 studs outer diameter, 6 studs inner diameter, 6 studs (120 LDU) thick. White plates sit 3.75 degrees between black ones, from radius 121 LDU outward.
- **Key parts:** 2419 3 x 6 plate without corners; its outline is the cross-section and its 8 LDU thickness the segment step
- **Mount:** No stud or underside is free for a host, so hold the ring through its open centre or frame it. The ring axis is horizontal, running front to back.
- **Adapt:** Change the radius together with the number of segments so the 8 LDU plates still just meet at the inner edge (radius about 61 LDU for 48).
- **Care:** The 3.75 degree turns use the play between studs and undersides, so the checks do not recognise the joints. Plates meet edge to edge at the inner rim.

## Place it

```json
"assets": ["../../examples/techniques/0199-wedge-plate-torus/model.mpd"]

{"id": "wedge-plate-torus", "ref": "0199.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 0 Black, 15 White. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0199.ldr` | result | Full closed ring of black pairs and white gap fillers. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0199](https://brick.camp/entry/wedge-plate-3x6-torus/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0199",
 "title": "Torus ring from 144 radial wedge plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large round doughnut ring, tyre or tube with a hole. 3 x 6 plates without corners stand radially around a horizontal axis like fan blades, 48 black pairs side by side along the axis. The studs of each plate sit in the underside of the next. A white plate, running across both, fills each outer wedge-shaped gap, and the clipped corners of the plate outline round off the tube.",
 "aliases": ["technique:0199"],
 "families": ["technique", "rings"],
 "subjects": ["doughnut shape", "torus", "large round tyre", "space station ring", "round portal or gate", "jet engine intake ring", "swim ring", "circular tube with a hole"],
 "techniques": ["polyhedron 48", "toroid"],
 "key_parts": ["2419"],
 "section": "0199.ldr",
 "model": "examples/techniques/0199-wedge-plate-torus/model.mpd",
 "model_sha256": "6da268308e60133f7b9b74b93e96330cdcd3ab796895a14603fc69cf7eff213a",
 "parts_digest": "b4117df68b2a9b17",
 "preview": "examples/techniques/0199-wedge-plate-torus/image.png",
 "source": "https://brick.camp/entry/wedge-plate-3x6-torus/"
}]
```

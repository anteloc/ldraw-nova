# Hollow cube-symmetric polyhedron from axles, hubs and clips

![Hollow cube-symmetric polyhedron from axles, hubs and clips](image.png)

- **Need:** an open geodesic-like frame or ball with angled struts
- **How it works:** Eight three-way hubs (57585) point their axles into 3L axle connectors (59443). Each connector's far end takes the bar of a bar-with-clip (48729b), and the clip grips an edge bar of one of six face plates (75937). The clip-on-bar joints swivel, so the struts settle at the needed angles.
- **Numbers:** Hub arms 120 degrees apart; 8 hubs on the cube diagonals, 6 face plates on the cube axes about 103 LDU from the centre; hub to connector centre 30 LDU, to clip part origin about 64; overall 11 x 11 x 11 studs; 62 parts, 24 struts; model tilted by about 35 degrees relative to the grid
- **Key parts:** 57585 three-way axle hub at each of 8 corners; 59443 axle connector as the strut; 48729b bar in the connector, clip on the face plate; 75937 face plate with bars taking four clips
- **Mount:** Each face plate has a central axle hole (visible as a cross) and studs on one face, so an axle or a few studs can mount the whole frame. Orientation is free; the plates face the plus and minus x, y and z directions from a centre near (38,-79,-76).
- **Adapt:** Change strut length with other connector or axle lengths to scale it. A single tripod is a reusable 120-degree joint.

## Place it

```json
"assets": ["../../examples/techniques/0182-open-polyhedron/model.mpd"]

{"id": "open-polyhedron", "ref": "0182.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 72 Dark_Bluish_Grey, 71 Light_Bluish_Grey, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0182.ldr` | result | Eight hub corners joined by axles and bar clips to six face plates. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0182](https://brick.camp/entry/cubeoctahedronesque/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0182",
 "title": "Hollow cube-symmetric polyhedron from axles, hubs and clips",
 "kind": "technique",
 "scope": "construction",
 "lesson": "an open geodesic-like frame or ball with angled struts. Eight three-way hubs (57585) point their axles into 3L axle connectors (59443). Each connector's far end takes the bar of a bar-with-clip (48729b), and the clip grips an edge bar of one of six face plates (75937). The clip-on-bar joints swivel, so the struts settle at the needed angles.",
 "aliases": ["technique:0182"],
 "families": ["technique", "solids"],
 "subjects": ["cuboctahedron", "polyhedron frame", "geodesic ball", "clip and bar joint", "three-way hub", "angled struts", "open sphere", "cage ball", "space station frame", "lattice sphere"],
 "techniques": ["polyhedron 6"],
 "key_parts": ["48729b", "57585", "59443", "75937"],
 "section": "0182.ldr",
 "model": "examples/techniques/0182-open-polyhedron/model.mpd",
 "model_sha256": "a8ef3d59bcacf4414ef80de73e0a75479199b284a9243162f729e539166bf289",
 "parts_digest": "feb53a56ebe4a250",
 "preview": "examples/techniques/0182-open-polyhedron/image.png",
 "source": "https://brick.camp/entry/cubeoctahedronesque/"
}]
```

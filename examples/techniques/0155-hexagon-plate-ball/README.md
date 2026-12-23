# Hollow ball of twenty hexagon plates

![Hollow ball of twenty hexagon plates](image.png)

- **Need:** a large hollow ball or soccer ball shape made of hexagon plates
- **How it works:** Twenty hexagonal 6 x 6 plates are joined edge to edge by thirty small clip blocks. Each block is two 1 x 1 clip plates side by side between two 1 x 2 plates, and its clips grip the edge handles of two neighbouring hexagons, so the faces meet at the ball's angle.
- **Numbers:** 20 hexagons and 30 connector blocks, 140 parts. Neighbouring faces turn about 41.8 degrees from each other (138.2 degrees inside). Face centres are about 137 LDU from the middle; overall about 16 studs (320 LDU). Each connector is 3 plates thick.
- **Key parts:** 27255 hexagon face with edge handles and a centre pin hole; 4085c clip that grips a hexagon handle; 3023b two per connector, sandwiching the two clip plates
- **Mount:** All hexagon studs face outward and each face has a centre pin hole, so the ball can be held by a pin or axle through a face, or rested on a ring under one face.
- **Adapt:** Keep the hexagon plate and the three-plate connector. Recolour faces for a soccer ball. The pentagon gaps can stay open or be given separate fillers.
- **Care:** The pentagon openings are not filled, so the inside shows.

## Place it

```json
"assets": ["../../examples/techniques/0155-hexagon-plate-ball/model.mpd"]

{"id": "hexagon-plate-ball", "ref": "0155.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange, 7 Light_Grey. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0155.ldr` | result | Truncated icosahedron: twenty studded hexagon faces linked by thirty clip blocks, pentagon gaps left open. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0155](https://brick.camp/entry/plate-6x6-hexagonal-icosahedron/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0155",
 "title": "Hollow ball of twenty hexagon plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large hollow ball or soccer ball shape made of hexagon plates. Twenty hexagonal 6 x 6 plates are joined edge to edge by thirty small clip blocks. Each block is two 1 x 1 clip plates side by side between two 1 x 2 plates, and its clips grip the edge handles of two neighbouring hexagons, so the faces meet at the ball's angle.",
 "aliases": ["technique:0155"],
 "families": ["technique", "solids"],
 "subjects": ["hollow ball from plates", "soccer ball", "large sphere with studs outside", "truncated icosahedron", "geodesic dome", "planet or globe", "twenty sided polyhedron", "hexagon panel sphere"],
 "techniques": ["polyhedron 20", "sphere"],
 "key_parts": ["27255", "3023b", "4085c"],
 "section": "0155.ldr",
 "model": "examples/techniques/0155-hexagon-plate-ball/model.mpd",
 "model_sha256": "2114e7baff886c1adf56d40fb152df94581c60b0e0d2f9c520aafb197cc5b9ca",
 "parts_digest": "5afe7e71c6b76c6c",
 "preview": "examples/techniques/0155-hexagon-plate-ball/image.png",
 "source": "https://brick.camp/entry/plate-6x6-hexagonal-icosahedron/"
}]
```

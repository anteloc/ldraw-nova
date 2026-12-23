# 45-degree tile grid with gaps on a jumper grid

![45-degree tile grid with gaps on a jumper grid](image.png)

- **Need:** diagonal tiled floor or paving with thin grout lines
- **How it works:** Each 2x2 tile sits on the single centre stud of a 1x2 jumper plate, which leaves it free to turn 45 degrees. The jumpers form a square lattice of 3-stud pitch, with 1x1 tiles at the nodes and 2x2 tiles in the cells, all level with the jumpers.
- **Numbers:** Tiles turned 45 degrees; centres offset 30 LDU in x and 30 in z (42.4 along the diagonal); gap about 2.4 LDU; lattice pitch 60 LDU; base 10x10 studs; top tiles at y=-24, base layer at y=-16
- **Key parts:** 3794b jumper plates giving the half-stud centre stud for each turned tile; 3068b turned top tiles, and unturned 2x2 cell fillers; 3070b 1x1 fillers at lattice nodes
- **Mount:** Studs up (-y). The model has no carrier: the undersides of jumpers and filler tiles (y=-8) press onto a plate or baseplate of at least 10x10 studs.
- **Adapt:** Extend the lattice by 3-stud cells. Turned tiles go on any jumper position. The diagonal pattern overhangs the base edge, so leave room or trim the edge tiles.

## Place it

```json
"assets": ["../../examples/techniques/0113-diagonal-tiles/model.mpd"]

{"id": "diagonal-tiles", "ref": "0113.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, -8, -60]}}
```

Its colours: 25 Orange, 4 Red, 14 Yellow, 46 Trans_Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0113.ldr` | result | Tiles turned 45 degrees on a lattice of jumpers, with small tiles filling the gaps. | `"on": {"socket_at": [10, -8, -60]}`; 100 undersides fit a host |

Source: [brick.camp 0113](https://brick.camp/entry/45deg-tile-grid-with-gaps-on-jumper-grid/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0113",
 "title": "45-degree tile grid with gaps on a jumper grid",
 "kind": "technique",
 "scope": "construction",
 "lesson": "diagonal tiled floor or paving with thin grout lines. Each 2x2 tile sits on the single centre stud of a 1x2 jumper plate, which leaves it free to turn 45 degrees. The jumpers form a square lattice of 3-stud pitch, with 1x1 tiles at the nodes and 2x2 tiles in the cells, all level with the jumpers.",
 "aliases": ["technique:0113"],
 "families": ["technique", "surfaces"],
 "subjects": ["45 degree tiles", "diagonal floor", "jumper plate grid", "rotated 2x2 tile", "paving with gaps", "road surface", "diamond pattern", "checkerboard at 45 degrees", "bathroom floor"],
 "techniques": [],
 "key_parts": ["3068b", "3070b", "3794b"],
 "section": "0113.ldr",
 "model": "examples/techniques/0113-diagonal-tiles/model.mpd",
 "model_sha256": "41a5a7e1523c3082c8e74565d2cdeb856cbd43da92fdf0c4ff416953ea7c0026",
 "parts_digest": "282055d8174d4251",
 "preview": "examples/techniques/0113-diagonal-tiles/image.png",
 "source": "https://brick.camp/entry/45deg-tile-grid-with-gaps-on-jumper-grid/"
}]
```

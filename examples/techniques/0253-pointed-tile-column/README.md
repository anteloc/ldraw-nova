# Octagonal column of interlocking pointed tiles

![Octagonal column of interlocking pointed tiles](image.png)

- **Need:** a decorative column with zigzag panels around eight sides
- **How it works:** Four 1 x 1 bricks with studs on two sides make a square core with a pointed 3 x 2 tile on each face. A four-side-stud brick lying on its side rests with one stud in a round tile hole, so the upper core turns 45 degrees and its tiles point down between the lower ones.
- **Numbers:** 8 faces, upper level turned 45 degrees; tile faces 28 LDU from the axis; tile centres 38.6 LDU apart in height between levels; about 100 LDU high without studs.
- **Key parts:** 22385 pentagon-shaped 3 x 2 tile facing each side; 26604 1 x 1 brick with two side studs, four per core; 4733 brick lying on its side as the turning pivot; 15535 round 2 x 2 tile with hole receiving the pivot stud; 4032a round 2 x 2 plates under each core
- **Mount:** The lower round plates give an underside to stand the column on; the upper core has four free studs on top, turned 45 degrees to the grid.
- **Adapt:** Stack further levels, alternating 0 and 45 degrees with a pivot between them. Keep the tiles 28 LDU from the axis so the points interlock.
- **Care:** The top studs are off the grid by 45 degrees. The pivot can turn freely, so align the upper level by hand. Some stacked parts differ by under 2 LDU from exact seating.

## Place it

```json
"assets": ["../../examples/techniques/0253-pointed-tile-column/model.mpd"]

{"id": "pointed-tile-column", "ref": "0253 - tile-column.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, -1.6, -10]}}
```

Its colours: 19 Tan, 71 Light_Bluish_Grey, 14 Yellow, 8 Dark_Grey, 0 Black. Add `"recolour": {"19": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0253 - tile-column.ldr` | result | Assembled column with two levels of pointed tiles turned 45 degrees to each other. | `"on": {"socket_at": [10, -1.6, -10]}`; 4 undersides fit a host; keep X -38 to 18, Z -18 to 38 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0253 - column-exploded.ldr` | exploded view | The same column pulled apart to show the cores, the pivot brick and the base plates. | – |

Source: [brick.camp 0253](https://brick.camp/entry/pentagonal-tile-column/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0253",
 "title": "Octagonal column of interlocking pointed tiles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a decorative column with zigzag panels around eight sides. Four 1 x 1 bricks with studs on two sides make a square core with a pointed 3 x 2 tile on each face. A four-side-stud brick lying on its side rests with one stud in a round tile hole, so the upper core turns 45 degrees and its tiles point down between the lower ones.",
 "aliases": ["technique:0253"],
 "families": ["technique", "rings"],
 "subjects": ["octagonal column", "eight sided pillar", "turned 45 degrees", "art deco tower", "zigzag cladding", "decorative lamp post", "table leg", "chevron panels on a round shaft"],
 "techniques": ["stud turn 45", "polygon 8"],
 "key_parts": ["15535", "22385", "26604", "4032a", "4733"],
 "section": "0253 - tile-column.ldr",
 "model": "examples/techniques/0253-pointed-tile-column/model.mpd",
 "model_sha256": "e42a8238a2adb04224936b485ad00bd20cb2e11b27ec6e079be05d5a5b4eed4b",
 "parts_digest": "fbc875db42859f82",
 "preview": "examples/techniques/0253-pointed-tile-column/image.png",
 "source": "https://brick.camp/entry/pentagonal-tile-column/"
}]
```

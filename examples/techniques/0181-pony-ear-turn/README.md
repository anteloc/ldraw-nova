# Flip stud direction with a tile between stud rows

![Flip stud direction with a tile between stud rows](image.png)

- **Need:** turn studs upside down within a two by two footprint
- **How it works:** A 1x2 tile stands on edge in the 8 LDU gap between the two stud rows of a 2x2 plate. A second 2x2 plate, upside down, takes the tile's other edge between its own stud rows, so the two plates face opposite ways.
- **Numbers:** Studs turned 180 degrees. Footprint 2x2 studs. Plate stud faces 20 LDU apart (the tile's width). Overall 36 LDU high including both plates and the bottom studs.
- **Key parts:** 3022 2x2 plate, one below and one upside down on top; 3069b 1x2 tile standing on edge, wedged between the stud rows
- **Mount:** Mount the lower plate by its underside; the upper plate's underside faces up and its studs face down.
- **Adapt:** Longer tiles and plates keep the same 20 LDU spacing between the stud faces.
- **Care:** Held only by friction of the tile between studs; no stud sits in a socket.

## Place it

```json
"assets": ["../../examples/techniques/0181-pony-ear-turn/model.mpd"]

{"id": "pony-ear-turn", "ref": "0181.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [50, 8, -10]}}
```

Its colours: 14 Yellow, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0181.ldr` | result | Two 2x2 plates facing opposite ways, held by one upright 1x2 tile between their studs. | `"on": {"socket_at": [50, 8, -10]}`; 4 undersides fit a host |

Source: [brick.camp 0181](https://brick.camp/entry/toples-turn/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0181",
 "title": "Flip stud direction with a tile between stud rows",
 "kind": "technique",
 "scope": "construction",
 "lesson": "turn studs upside down within a two by two footprint. A 1x2 tile stands on edge in the 8 LDU gap between the two stud rows of a 2x2 plate. A second 2x2 plate, upside down, takes the tile's other edge between its own stud rows, so the two plates face opposite ways.",
 "aliases": ["technique:0181"],
 "families": ["technique", "directions"],
 "subjects": ["upside down plate trick", "reverse stud direction small", "180 degree SNOT", "flip building direction with a tile", "tile wedged between studs", "underside on top without brackets"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3022", "3069b"],
 "section": "0181.ldr",
 "model": "examples/techniques/0181-pony-ear-turn/model.mpd",
 "model_sha256": "7ea336ea4b724863f7157ca11add9f3f0690064368c7f5d09d36c216cffe2fea",
 "parts_digest": "a9685f9cc74ca26d",
 "preview": "examples/techniques/0181-pony-ear-turn/image.png",
 "source": "https://brick.camp/entry/toples-turn/"
}]
```

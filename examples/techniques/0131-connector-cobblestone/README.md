# Cobblestone paving from interlocked Technic connectors

![Cobblestone paving from interlocked Technic connectors](image.png)

- **Need:** Bumpy cobblestone street or paving texture with rounded stones
- **How it works:** Four connectors are plugged into each other in a square, each head turned 90 degrees from the last, the side stud of one pushing into the open bore of the next. The rounded heads pointing different ways read as cobbles, and the square units repeat in a flat grid.
- **Numbers:** One unit is 4 connectors turned 90 degrees to each other, 2 x 2 studs; unit pitch 40 LDU, connector pitch 20 LDU. Shown field: 4 x 4 units, 64 connectors, 8 x 8 studs.
- **Key parts:** 3651 the cobble: rounded head on top, side stud and bore lock the neighbours, stem hangs below
- **Mount:** Heads form the visible surface with no studs on top; the stems point down and are free under the field.
- **Adapt:** Extend in 40 LDU units in both directions, or leave out single connectors for a tree or post. A 16 x 16 stud field takes 256 connectors.
- **Care:** The press fit is tight and takes up the parts' tolerances over even short runs, so large fields get strained.

## Place it

```json
"assets": ["../../examples/techniques/0131-connector-cobblestone/model.mpd"]

{"id": "connector-cobblestone", "ref": "0131 - connector-cobblestone.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [150.172, -20, 20], "stud_axis": "+X"}}
```

Its colours: 71 Light_Bluish_Grey, 14 Yellow, 25 Orange. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0131 - connector-cobblestone.ldr` | result | Flat 8 x 8 stud field of sixteen four-connector units. | `"under": {"stud_at": [150.172, -20, 20], "stud_axis": "+X"}`; 4 studs fit a host |
| `3651.dat` | aid | One connector shown alone above the field to show its shape. | a part: `part 3651` lists its studs and undersides |

Source: [brick.camp 0131](https://brick.camp/entry/technic-axle-pin-connector-cobblestone/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0131",
 "title": "Cobblestone paving from interlocked Technic connectors",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Bumpy cobblestone street or paving texture with rounded stones. Four connectors are plugged into each other in a square, each head turned 90 degrees from the last, the side stud of one pushing into the open bore of the next. The rounded heads pointing different ways read as cobbles, and the square units repeat in a flat grid.",
 "aliases": ["technique:0131"],
 "families": ["technique", "surfaces"],
 "subjects": ["cobblestone street", "paving stones texture", "bumpy road surface", "old town pavement", "rounded stone floor", "castle courtyard ground", "8 x 8 stud textured floor", "flat repeating pattern of rounded bumps"],
 "techniques": [],
 "key_parts": ["3651"],
 "section": "0131 - connector-cobblestone.ldr",
 "model": "examples/techniques/0131-connector-cobblestone/model.mpd",
 "model_sha256": "4703c03730b4d1ebcbdd79571b732dbe868f697c89f0c1f73dde831167b67339",
 "parts_digest": "677bda4e18635497",
 "preview": "examples/techniques/0131-connector-cobblestone/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-cobblestone/"
}]
```

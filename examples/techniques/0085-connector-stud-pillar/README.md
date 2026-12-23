# Square pillar with studs on four sides from Technic connectors

![Square pillar with studs on four sides from Technic connectors](image.png)

- **Need:** a slim square pillar with studs facing all four sides
- **How it works:** Two layers of four Technic pin connectors with studs sit in pinwheels, axle ends up in the top layer and down in the bottom one. Their outward studs take an upright 2 x 4 plate on each side.
- **Numbers:** Outer body 56 x 56 x 80 LDU (7 plates square, 4 studs tall); core blocks 40 x 40 x 40; side studs used at two heights 20 LDU apart; 8 connectors and 4 plates; studs face 4 directions.
- **Key parts:** 3651 core block: one outward stud per connector holds a side plate; 3020 upright side plate, studs facing out
- **Mount:** The four side plates give free studs facing +X, -X, +Z and -Z. The top and bottom ends show cross-shaped axle holes and no studs.
- **Adapt:** Plates or other parts two studs wide can replace the side faces. Keep the two connector layers back to back so the side studs stay 20 LDU apart.
- **Care:** The author considers it improvable.

## Place it

```json
"assets": ["../../examples/techniques/0085-connector-stud-pillar/model.mpd"]

{"id": "connector-stud-pillar", "ref": "0085 - connector-stud-pillar.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [76, 4, -2.001], "stud_axis": [0.0, 0.0, -0.999999]}}
```

Its colours: 71 Light_Bluish_Grey, 14 Yellow. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0085 - connector-stud-pillar.ldr` | result | Finished pillar with four upright 2 x 4 plates around eight connectors. | `"under": {"stud_at": [76, 4, -2.001], "stud_axis": [0.0, 0.0, -0.999999]}`; 8 studs fit a host |
| `0085 - pillar-open.ldr` | other view | Same pillar with two plates left off to show the connector core. | – |
| `0085 - connector-core-exploded.ldr` | exploded view | The eight connectors pulled apart to show how they are turned. | – |

Source: [brick.camp 0085](https://brick.camp/entry/technic-axle-pin-connector-plate-cuboid/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0085",
 "title": "Square pillar with studs on four sides from Technic connectors",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a slim square pillar with studs facing all four sides. Two layers of four Technic pin connectors with studs sit in pinwheels, axle ends up in the top layer and down in the bottom one. Their outward studs take an upright 2 x 4 plate on each side.",
 "aliases": ["technique:0085"],
 "families": ["technique", "directions"],
 "subjects": ["square pillar studs on four sides", "post for sideways building", "mudguards end to end", "column core with side studs", "join four panels around a centre", "Technic connector SNOT core", "small tower studded walls"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["3020", "3651"],
 "section": "0085 - connector-stud-pillar.ldr",
 "model": "examples/techniques/0085-connector-stud-pillar/model.mpd",
 "model_sha256": "c93d3249a493fae4131f0dd90647e77135b2ec489795c7a27c00e913556ce6a5",
 "parts_digest": "4c9bc81c71644b10",
 "preview": "examples/techniques/0085-connector-stud-pillar/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-plate-cuboid/"
}]
```

# Turn an axle 45 degrees with an old gear

![Turn an axle 45 degrees with an old gear](image.png)

- **Need:** Two parallel Technic axles with their crosses turned 45 degrees apart
- **How it works:** The old 24-tooth gear has three axle holes, and an off-centre hole is turned 45 degrees against the centre hole. One axle in the centre hole sits as a plus while a second in an outer hole sits as an X, both parallel.
- **Numbers:** Axle cross turned 45 degrees; axle centres 16 LDU apart; gear about 3 studs across and 20 LDU thick; both axles 3 studs long, sticking out 20 LDU on each side.
- **Key parts:** 3648a Old gear whose centre and off-centre axle holes differ by 45 degrees; 4519 Axles, one in the centre hole and one in an off-centre hole
- **Mount:** Both axles are free at both ends to plug into axle holes, connectors or wheels; the gear teeth stay free.
- **Adapt:** Use an off-centre axle as the turned output. Keep the 16 LDU spacing; axle length is free to change.
- **Care:** The gear fixes both axles into one rigid body: this changes orientation, it is not a drive between two shafts.

## Place it

```json
"assets": ["../../examples/techniques/0233-gear-axle-turn-45/model.mpd"]

{"id": "gear-axle-turn-45", "ref": "0233.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 0 Black, 7 Light_Grey. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0233.ldr` | result | Old 24-tooth gear holding a plus axle in the centre and an X axle 16 LDU away. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0233](https://brick.camp/entry/old-24-gear-axle-turn/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0233",
 "title": "Turn an axle 45 degrees with an old gear",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Two parallel Technic axles with their crosses turned 45 degrees apart. The old 24-tooth gear has three axle holes, and an off-centre hole is turned 45 degrees against the centre hole. One axle in the centre hole sits as a plus while a second in an outer hole sits as an X, both parallel.",
 "aliases": ["technique:0233"],
 "families": ["technique", "angles"],
 "subjects": ["rotate Technic axle 45 degrees", "axle cross X to plus", "diagonal axle orientation", "off-centre axle turned 45", "Technic angle adapter with gear", "align angled beam on parallel axle", "old 24 tooth gear three holes"],
 "techniques": ["axle turn 45"],
 "key_parts": ["3648a", "4519"],
 "section": "0233.ldr",
 "model": "examples/techniques/0233-gear-axle-turn-45/model.mpd",
 "model_sha256": "7d4c7e3b31c04f16fb57e47dc62d8f3c7c27cea968df9b010a48da68f86cccc2",
 "parts_digest": "c1c3c76ce745402b",
 "preview": "examples/techniques/0233-gear-axle-turn-45/image.png",
 "source": "https://brick.camp/entry/old-24-gear-axle-turn/"
}]
```

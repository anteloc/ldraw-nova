# Closed 18-sided vertical ring from one repeated part

![Closed 18-sided vertical ring from one repeated part](image.png)

- **Need:** a round hoop or wheel rim with no off-grid plates
- **How it works:** Eighteen copies of part 2342 are chained into a ring, each turned 20 degrees from the previous one about the ring's axis. The model shows the placement, but not which feature of one part holds the next; a single stud or boss joint that allows rotation is likely.
- **Numbers:** 18 sides; 20 degrees per step; neighbouring part origins about 40.6 LDU apart (7 along, 40 up in the previous part's frame); ring of origins about 235 LDU across; overall 14 x 2 x 14 studs (280 x 40 x 280 LDU)
- **Key parts:** 2342 the only part; each copy is one side of the 18-gon
- **Mount:** The ring stands upright with its axis along z. The lowest units (around item 0 and the far side) can seat on the host through their own undersides or bases. The picture shows paired studs on ledges facing into the ring on some units, and ring-shaped bosses on the side faces.
- **Adapt:** The step angle is 360/N and the radius is about 40.6/(2 sin(180/N)) LDU. Changing N depends on the joint allowing that angle. A partial chain gives an arc.

## Place it

```json
"assets": ["../../examples/techniques/0051-vertical-ring/model.mpd"]

{"id": "vertical-ring", "ref": "0051 - ring.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, -14, 0], "socket_axis": "-X"}}
```

Its colours: 14 Yellow. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0051 - ring.ldr` | result | 18 units of 2342 closed into a vertical circle in the x-y plane, axis along z | `"on": {"socket_at": [-10, -14, 0], "socket_axis": "-X"}`; 1 underside fits a host; other parts reach 3.7 LDU past it, so join through a 1 x 1 round plate (85861) |
| `2342.dat` | segment | One 2342 shown apart at z=-100 to display the repeated part; not part of the ring | a part: `part 2342` lists its studs and undersides |

Source: [brick.camp 0051](https://brick.camp/entry/control-panel-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0051",
 "title": "Closed 18-sided vertical ring from one repeated part",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a round hoop or wheel rim with no off-grid plates. Eighteen copies of part 2342 are chained into a ring, each turned 20 degrees from the previous one about the ring's axis. The model shows the placement, but not which feature of one part holds the next; a single stud or boss joint that allows rotation is likely.",
 "aliases": ["technique:0051"],
 "families": ["technique", "rings"],
 "subjects": ["ring", "circle", "18-sided polygon", "hoop", "wheel rim", "curved chain", "control panel 2342", "round window", "ferris wheel", "tunnel"],
 "techniques": ["polygon 18", "circle"],
 "key_parts": ["2342"],
 "section": "0051 - ring.ldr",
 "model": "examples/techniques/0051-vertical-ring/model.mpd",
 "model_sha256": "4a2993d39982dedab14dd9c6b599f78b25f5b7a9522c9ba67f0dca6667b970ca",
 "parts_digest": "a2cdab9d2537a69d",
 "preview": "examples/techniques/0051-vertical-ring/image.png",
 "source": "https://brick.camp/entry/control-panel-ring/"
}]
```

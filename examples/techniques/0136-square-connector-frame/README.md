# Small square frame of 90 degree connectors

![Small square frame of 90 degree connectors](image.png)

- **Need:** Small square Technic frame with round holes at corners
- **How it works:** Four right-angle connectors are joined arm to arm with short 2L axles (not drawn). Each turns 90 degrees, so four close a square with a hub hole at every corner.
- **Numbers:** 4 sides, 90 degree corners; hub pitch 60 LDU (3 studs); about 78 LDU square outside (4 studs); 20 LDU thick.
- **Key parts:** 32014 square corner marked 6; its two arms make half of each neighbouring side
- **Mount:** Lies flat, one stud thick. Each corner has an open round hub hole, facing up and down, free for a pin or axle into the model.
- **Adapt:** Use longer axles with connectors between corners for bigger squares or rectangles; opposite sides must stay equal.
- **Care:** The short 2L axles (32062) that join the arms are not in the model: add one at each joint.

## Place it

```json
"assets": ["../../examples/techniques/0136-square-connector-frame/model.mpd"]

{"id": "square-connector-frame", "ref": "0136 - square-connector-frame.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0136 - square-connector-frame.ldr` | result | Closed square frame of four connectors. | see Mount: no free stud or underside that a host can reach |
| `32014.dat` | aid | Single connector turned to show its shape; not part of the ring. | a part: `part 32014` lists its studs and undersides |

Source: [brick.camp 0136](https://brick.camp/entry/technic-axle-pin-connector-type6-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0136",
 "title": "Small square frame of 90 degree connectors",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Small square Technic frame with round holes at corners. Four right-angle connectors are joined arm to arm with short 2L axles (not drawn). Each turns 90 degrees, so four close a square with a hub hole at every corner.",
 "aliases": ["technique:0136"],
 "families": ["technique", "rings"],
 "subjects": ["small square frame", "square window frame", "Technic square ring", "picture frame", "frame with corner holes", "lantern or cage side", "90 degree corner loop", "4 x 4 stud hollow square"],
 "techniques": ["polygon 4"],
 "key_parts": ["32014"],
 "section": "0136 - square-connector-frame.ldr",
 "model": "examples/techniques/0136-square-connector-frame/model.mpd",
 "model_sha256": "0f7f3ad194574c6a90785d1e0f16a8c49711da73e0005c9c8fbdded26dabb3a5",
 "parts_digest": "e09837fdde8746a5",
 "preview": "examples/techniques/0136-square-connector-frame/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-type6-ring/"
}]
```

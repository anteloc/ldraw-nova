# Round plates facing each other through a minifig wrench

![Round plates facing each other through a minifig wrench](image.png)

- **Need:** Tiny 1x1 column with sockets on both top and bottom
- **How it works:** The hex ring of a minifig wrench takes the stud of a 1 x 1 round plate from below and the stud of a flipped round plate from above. The two plates then face opposite ways and the wrench handle sticks out sideways.
- **Numbers:** Studs tilted 180 degrees. Column 24 high (8 + 8 + 8), 1 stud wide; about 3 studs long with the handle.
- **Key parts:** 55300 minifig wrench whose hex ring holds both studs; 6141 1 x 1 round plate, one upright and one flipped
- **Mount:** Both outer faces are sockets: the lower one sits on a stud and the upper one accepts a stud. The handle points sideways toward -X.
- **Adapt:** The wrench can be turned about the stud axis to aim the handle. Keep the two plate origins 8 apart.

## Place it

```json
"assets": ["../../examples/techniques/0079-wrench-flipped-round-plates/model.mpd"]

{"id": "wrench-flipped-round-plates", "ref": "0079 - wrench-flipped-round-plates.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [28, 16, 0]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0079 - wrench-flipped-round-plates.ldr` | result | Wrench ring clamped between an upright and a flipped 1 x 1 round plate. | `"on": {"socket_at": [28, 16, 0]}`; 1 underside fits a host |
| `0079 - wrench-flipped-round-plates-exploded.ldr` | exploded view | The same three parts pulled apart vertically. | – |

Source: [brick.camp 0079](https://brick.camp/entry/wrench-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0079",
 "title": "Round plates facing each other through a minifig wrench",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Tiny 1x1 column with sockets on both top and bottom. The hex ring of a minifig wrench takes the stud of a 1 x 1 round plate from below and the stud of a flipped round plate from above. The two plates then face opposite ways and the wrench handle sticks out sideways.",
 "aliases": ["technique:0079"],
 "families": ["technique", "directions"],
 "subjects": ["stud reverser 1x1", "handle sticking out of a post", "tiny lever", "tap or valve handle", "crank detail", "upside down stud connection", "small antenna arm"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["55300", "6141"],
 "section": "0079 - wrench-flipped-round-plates.ldr",
 "model": "examples/techniques/0079-wrench-flipped-round-plates/model.mpd",
 "model_sha256": "3e4cd1d5ff6482b8eee95fccd5cf1a2e1ce9b6f2d5aa4d2a70e5984af0b53562",
 "parts_digest": "be38e5c298093f9f",
 "preview": "examples/techniques/0079-wrench-flipped-round-plates/image.png",
 "source": "https://brick.camp/entry/wrench-snot/"
}]
```

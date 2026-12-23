# Octagon ring of 135 degree connectors

![Octagon ring of 135 degree connectors](image.png)

- **Need:** Regular octagon frame or eight-sided ring
- **How it works:** Eight 135 degree connectors are chained arm to arm with short 2L axles (not drawn). Each corner turns 45 degrees, so eight make a closed regular octagon.
- **Numbers:** 8 sides, 135 degree corners, 45 degree turn each; hub pitch 60 LDU; hub centres about 145 LDU across flats, 157 across corners; 20 LDU thick.
- **Key parts:** 32192 ring corner marked 4; its two arms make half of each neighbouring side
- **Mount:** Lies flat, one stud thick. Each corner has an open round hub hole, facing up and down, free for a pin or axle into the model.
- **Adapt:** Lengthen all sides equally with longer axles or connectors between corners. Two corners give a 90 degree chamfered turn, four a half octagon arch.
- **Care:** The short 2L axles (32062) that join the arms are not in the model: add one at each joint.

## Place it

```json
"assets": ["../../examples/techniques/0134-octagon-connector-ring/model.mpd"]

{"id": "octagon-connector-ring", "ref": "0134 - octagon-connector-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0134 - octagon-connector-ring.ldr` | result | Closed regular octagon in alternating colours. | see Mount: no free stud or underside that a host can reach |
| `32192.dat` | aid | Single connector turned to show its shape; not part of the ring. | a part: `part 32192` lists its studs and undersides |

Source: [brick.camp 0134](https://brick.camp/entry/technic-axle-pin-connector-type4-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0134",
 "title": "Octagon ring of 135 degree connectors",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Regular octagon frame or eight-sided ring. Eight 135 degree connectors are chained arm to arm with short 2L axles (not drawn). Each corner turns 45 degrees, so eight make a closed regular octagon.",
 "aliases": ["technique:0134"],
 "families": ["technique", "rings"],
 "subjects": ["octagon ring", "eight-sided frame", "small wheel rim", "steering wheel shape", "octagonal window", "45 degree chamfered corners", "round-ish tower outline", "porthole frame"],
 "techniques": ["axle tilt 45", "axle tilt 90", "polygon 8"],
 "key_parts": ["32192"],
 "section": "0134 - octagon-connector-ring.ldr",
 "model": "examples/techniques/0134-octagon-connector-ring/model.mpd",
 "model_sha256": "1ba700292220e45a3735d86476ddb32dd1faeec8c89d3a7fdfdcca41d6a1c460",
 "parts_digest": "3384245205004386",
 "preview": "examples/techniques/0134-octagon-connector-ring/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-type4-ring/"
}]
```

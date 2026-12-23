# Near pentagon from five 112.5 degree connectors

![Near pentagon from five 112.5 degree connectors](image.png)

- **Need:** Five-sided ring from Technic connectors, nearly a pentagon
- **How it works:** Five 112.5 degree connectors are chained arm to arm with short 2L axles (not drawn), each turning the chain by 67.5 degrees. A true pentagon needs 72 degrees, so the chain as shown stays open at one side.
- **Numbers:** 5 corners, 112.5 degrees each, 67.5 degree turn each, 337.5 degrees in total (22.5 short); hub pitch 60 LDU; the two end hubs sit about 72 LDU apart instead of 60; 20 LDU thick.
- **Key parts:** 32015 ring corner marked 5; its two arms make half of each neighbouring side
- **Mount:** Lies flat, one stud thick. Each corner has an open round hub hole, facing up and down, free for a pin or axle into the model.
- **Adapt:** Leave it open as a claw, clamp or C shape. Closing it needs about 4.5 degrees of extra bend at every corner.
- **Care:** The short 2L axles (32062) that join the arms are not in the model: add one at each joint. Not an exact pentagon: there is a gap between the two end arms, and closing it would strain the joints.

## Place it

```json
"assets": ["../../examples/techniques/0135-near-pentagon-ring/model.mpd"]

{"id": "near-pentagon-ring", "ref": "0135 - near-pentagon-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0135 - near-pentagon-ring.ldr` | result | Open five-corner chain forming an almost closed pentagon. | see Mount: no free stud or underside that a host can reach |
| `32015.dat` | aid | Single connector turned to show its shape; not part of the ring. | a part: `part 32015` lists its studs and undersides |

Source: [brick.camp 0135](https://brick.camp/entry/technic-axle-pin-connector-type5-ringish/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0135",
 "title": "Near pentagon from five 112.5 degree connectors",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Five-sided ring from Technic connectors, nearly a pentagon. Five 112.5 degree connectors are chained arm to arm with short 2L axles (not drawn), each turning the chain by 67.5 degrees. A true pentagon needs 72 degrees, so the chain as shown stays open at one side.",
 "aliases": ["technique:0135"],
 "families": ["technique", "rings"],
 "subjects": ["pentagon ring", "five-sided frame", "C shaped ring with a gap", "claw or grabber outline", "open shackle", "five point wheel", "bent chain of connectors", "almost regular pentagon"],
 "techniques": ["axle tilt 23", "axle tilt 68", "polygon 5"],
 "key_parts": ["32015"],
 "section": "0135 - near-pentagon-ring.ldr",
 "model": "examples/techniques/0135-near-pentagon-ring/model.mpd",
 "model_sha256": "8b2ce4aba149a1672738b56b306fd27e7ff13695aa66d9a39970193868950529",
 "parts_digest": "de242e3531ec60b3",
 "preview": "examples/techniques/0135-near-pentagon-ring/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-type5-ringish/"
}]
```

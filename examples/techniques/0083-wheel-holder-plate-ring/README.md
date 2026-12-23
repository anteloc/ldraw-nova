# Large circle of 80 stacked wheel-holder plates

![Large circle of 80 stacked wheel-holder plates](image.png)

- **Need:** A big thin circle or hoop with a twisted rope look
- **How it works:** Each 1 x 4 plate with wheel pins sits on the studs of the previous one, shifted one stud along and turned 4.5 degrees. Repeating the same tip 80 times closes a full circle.
- **Numbers:** 80 plates, 4.5 degrees each. About 80 x 80 plates (640) across, 1 stud thick. Origin radius 287, step 22.55 between origins; each plate is slanted about 27 degrees from the tangent.
- **Key parts:** 2926 1 x 4 plate with two wheel pins, the only repeated unit
- **Mount:** Stands in a vertical plane, axis along Z. No free mounting point is designed in; support it at the bottom or lay it flat.
- **Adapt:** Keep the 4.5 degree turn and 22.55 step for this radius; for another count set the turn to 360 divided by the count.
- **Care:** The 4.5 degree turns use the play between studs and undersides, so the checks do not recognise the joints.

## Place it

```json
"assets": ["../../examples/techniques/0083-wheel-holder-plate-ring/model.mpd"]

{"id": "wheel-holder-plate-ring", "ref": "0083 - wheel-holder-plate-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0083 - wheel-holder-plate-ring.ldr` | result | Upright hoop of 80 plates alternating yellow and orange. | see Mount: no free stud or underside that a host can reach |
| `2926.dat` | segment | A single wheel-holder plate shown enlarged in the middle. | a part: `part 2926` lists its studs and undersides |

Source: [brick.camp 0083](https://brick.camp/entry/plate-1x4-wheels-holder-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0083",
 "title": "Large circle of 80 stacked wheel-holder plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A big thin circle or hoop with a twisted rope look. Each 1 x 4 plate with wheel pins sits on the studs of the previous one, shifted one stud along and turned 4.5 degrees. Repeating the same tip 80 times closes a full circle.",
 "aliases": ["technique:0083"],
 "families": ["technique", "rings"],
 "subjects": ["giant hoop", "big circle ring", "portal or stargate", "round frame", "wreath", "ferris wheel rim", "twisted rope circle", "clock face border"],
 "techniques": ["polygon 80", "circle"],
 "key_parts": ["2926"],
 "section": "0083 - wheel-holder-plate-ring.ldr",
 "model": "examples/techniques/0083-wheel-holder-plate-ring/model.mpd",
 "model_sha256": "e4bfa67fa4d2a8c6e8c370b2cb944261c98411c4f43a2b0e0277bdb44f830501",
 "parts_digest": "87b0164f9f65c259",
 "preview": "examples/techniques/0083-wheel-holder-plate-ring/image.png",
 "source": "https://brick.camp/entry/plate-1x4-wheels-holder-ring/"
}]
```

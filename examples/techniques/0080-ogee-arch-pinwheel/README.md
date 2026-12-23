# Twelve ogee arches forming a pinwheel ring

![Twelve ogee arches forming a pinwheel ring](image.png)

- **Need:** A round star or swirl shaped wheel made of bricks
- **How it works:** Twelve ogee arches are each turned 30 degrees further about one horizontal axis, so their curved legs nest around a common centre. No stud or pin joint between them was found; they only touch. Alternating colours show the swirl.
- **Numbers:** 12 arches, 30 degrees each. About 22 x 22 plates (176) across and 1 stud thick. Arch origins lie at radius 62 from the centre.
- **Key parts:** 88292 1 x 3 x 2 ogee arch, repeated around the axis
- **Mount:** Stands in a vertical plane with the axis along Z. Outer studs and sockets point around the ring; no dedicated mounting joint is shown.
- **Adapt:** Keep 12 copies at 30 degrees and radius 62 so the legs nest; colours can change.
- **Care:** No joint found between the arches, so it needs whatever support the larger model provides.

## Place it

```json
"assets": ["../../examples/techniques/0080-ogee-arch-pinwheel/model.mpd"]

{"id": "ogee-arch-pinwheel", "ref": "0080.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0080.ldr` | result | Full upright ring of twelve arches in alternating yellow and orange. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0080](https://brick.camp/entry/arch-1x3x2-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0080",
 "title": "Twelve ogee arches forming a pinwheel ring",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A round star or swirl shaped wheel made of bricks. Twelve ogee arches are each turned 30 degrees further about one horizontal axis, so their curved legs nest around a common centre. No stud or pin joint between them was found; they only touch. Alternating colours show the swirl.",
 "aliases": ["technique:0080"],
 "families": ["technique", "rings"],
 "subjects": ["pinwheel", "candy swirl", "rose window", "twelve point star", "gear like wheel", "snowflake decoration", "round wall ornament", "flower shape"],
 "techniques": ["polygon 12", "star 12"],
 "key_parts": ["88292"],
 "section": "0080.ldr",
 "model": "examples/techniques/0080-ogee-arch-pinwheel/model.mpd",
 "model_sha256": "a7f660a27ee550742aebe034fb8558c653bcdbf84519433effe3d11b74e8096f",
 "parts_digest": "1a9380bee8b505a2",
 "preview": "examples/techniques/0080-ogee-arch-pinwheel/image.png",
 "source": "https://brick.camp/entry/arch-1x3x2-ring/"
}]
```

# Sixteen-sided ring from handled stud bricks

![Sixteen-sided ring from handled stud bricks](image.png)

- **Need:** round ring of small parts with studs on many faces
- **How it works:** Sixteen 1 x 2 bricks with extra studs and an angled handle are chained end to end, each handle reaching into its neighbour. Every part is turned 22.5 degrees from the last, closing a circle with the top studs facing the centre.
- **Numbers:** 16 sides, 22.5 degrees per part, part origins about 81 LDU from the centre and 31 LDU apart. About 12 x 12 studs, 1 stud thick.
- **Key parts:** 15071 brick with studs on several faces and an angled handle that links it to the next
- **Mount:** Side studs face both ways along the ring axis and top studs face inward; the ring axis is along X in the file.
- **Adapt:** Keep all 16 parts and the 22.5 degree step; rings could be stacked along the axis on the side studs for a wider band.
- **Care:** Positions are rounded. The checks do not recognise the handle in its neighbour as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0055-handle-brick-ring/model.mpd"]

{"id": "handle-brick-ring", "ref": "0055 - handle-brick-ring.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-30, -23, -99], "stud_axis": "+X"}}
```

Its colours: 4 Red, 25 Orange. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0055 - handle-brick-ring.ldr` | result | Closed ring of sixteen alternating red and orange parts. | `"under": {"stud_at": [-30, -23, -99], "stud_axis": "+X"}`; 2 studs fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `15071.dat` | aid | One part alone in the centre to show its shape. | a part: `part 15071` lists its studs and undersides |

Source: [brick.camp 0055](https://brick.camp/entry/minifig-blaster-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0055",
 "title": "Sixteen-sided ring from handled stud bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "round ring of small parts with studs on many faces. Sixteen 1 x 2 bricks with extra studs and an angled handle are chained end to end, each handle reaching into its neighbour. Every part is turned 22.5 degrees from the last, closing a circle with the top studs facing the centre.",
 "aliases": ["technique:0055"],
 "families": ["technique", "rings"],
 "subjects": ["sixteen sided ring", "small circle with studs", "decorative wreath", "gear or cog shape", "porthole frame", "halo ring", "circular window", "ring with studs on both faces"],
 "techniques": ["stud tilt 6", "stud tilt 11", "stud tilt 17", "stud tilt 23", "stud tilt 28", "stud tilt 34", "stud tilt 39", "stud tilt 45", "stud turn 6", "stud turn 11", "stud turn 17", "stud turn 23", "stud turn 28", "stud turn 34", "stud turn 39", "stud turn 45", "polygon 16", "circle"],
 "key_parts": ["15071"],
 "section": "0055 - handle-brick-ring.ldr",
 "model": "examples/techniques/0055-handle-brick-ring/model.mpd",
 "model_sha256": "57dd54a2788e031ae0ac672cd11584a6c3ff42310f2b9cfb5080bc80e4ece70d",
 "parts_digest": "e23e1131a34c0946",
 "preview": "examples/techniques/0055-handle-brick-ring/image.png",
 "source": "https://brick.camp/entry/minifig-blaster-ring/"
}]
```

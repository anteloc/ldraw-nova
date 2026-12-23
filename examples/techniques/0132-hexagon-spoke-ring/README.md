# Hexagon ring with six outward spokes

![Hexagon ring with six outward spokes](image.png)

- **Need:** Hexagonal ring or six-pointed frame from Technic connectors
- **How it works:** Six three-way connectors each give two arms to the ring and one arm pointing outward. Arm ends of neighbours meet and are joined by short 2L axles (not drawn), so the 120 degree arms close a regular hexagon.
- **Numbers:** 6 sides, 120 degree corners, 60 degree turn per corner; hub pitch 60 LDU (3 studs); arm tips 180 LDU across opposite points; 20 LDU thick.
- **Key parts:** 10288 corner: two arms form the hexagon side halves, the third is a spoke
- **Mount:** Lies flat, one stud thick. Each corner has an open round hub hole, facing up and down, free for a pin or axle into the model. The six spoke ends are free axle holes.
- **Adapt:** Lengthen sides with longer axles or beams between the arm ends, keeping all six equal. The free spokes take axles to hang further parts or tile more hexagons.
- **Care:** The short 2L axles (32062) that join the arms are not in the model: add one at each joint.

## Place it

```json
"assets": ["../../examples/techniques/0132-hexagon-spoke-ring/model.mpd"]

{"id": "hexagon-spoke-ring", "ref": "0132 - hexagon-spoke-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0132 - hexagon-spoke-ring.ldr` | result | Regular hexagon of six connectors with six radial arms. | see Mount: no free stud or underside that a host can reach |
| `10288.dat` | aid | Single connector turned to show its shape; not part of the ring. | a part: `part 10288` lists its studs and undersides |

Source: [brick.camp 0132](https://brick.camp/entry/technic-axle-pin-connector-3x120-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0132",
 "title": "Hexagon ring with six outward spokes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Hexagonal ring or six-pointed frame from Technic connectors. Six three-way connectors each give two arms to the ring and one arm pointing outward. Arm ends of neighbours meet and are joined by short 2L axles (not drawn), so the 120 degree arms close a regular hexagon.",
 "aliases": ["technique:0132"],
 "families": ["technique", "rings"],
 "subjects": ["hexagon ring", "six-pointed star frame", "snowflake shape", "honeycomb cell", "hexagonal wheel or hub", "ship's wheel shape", "molecule ring structure", "60 degree angle frame"],
 "techniques": ["axle tilt 60", "polygon 6", "star 6"],
 "key_parts": ["10288"],
 "section": "0132 - hexagon-spoke-ring.ldr",
 "model": "examples/techniques/0132-hexagon-spoke-ring/model.mpd",
 "model_sha256": "f0b293ecc89b0853b1507f7dbe300da0357c3fd3de5846bcdb49e31297f55ea4",
 "parts_digest": "e85316c50e771cc2",
 "preview": "examples/techniques/0132-hexagon-spoke-ring/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-3x120-ring/"
}]
```

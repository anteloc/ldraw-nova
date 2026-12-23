# Hexagonal ring from tipper ends and side-recess bricks

![Hexagonal ring from tipper ends and side-recess bricks](image.png)

- **Need:** a large hexagon frame or ring with studs facing forward
- **How it works:** Six 2 x 4 x 2 bricks stand radially, 2 x 4 studs facing forward. Between each pair, two Tipper End pieces back to back make a 60 degree wedge side, their studs plugging into the bricks' recessed long sides.
- **Numbers:** 6 sides, 60 degrees per unit, 3 parts per unit, 18 parts; brick centres 115 LDU from the middle; about 320 x 296 LDU (16 studs by 37 plates); bricks 48 LDU deep, paired tipper ends 40.
- **Key parts:** 30022 wedge whose slanted ends set the 60 degree corner; used in back to back pairs; 6061b radial brick with recesses in its long sides that receive the wedge studs
- **Mount:** Studs on the bricks and on the wedge faces remain free, the brick studs facing forward (-Z). Stand the ring upright or lay it flat with studs up.
- **Adapt:** Keep six units of 60 degrees. Recolour freely or add plates and tiles on the free forward and outer studs.

## Place it

```json
"assets": ["../../examples/techniques/0090-tipper-end-hexagon/model.mpd"]

{"id": "tipper-end-hexagon", "ref": "0090 - tipper-end-hexagon.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [239.79, 12.593, 25.515], "socket_axis": "+Z"}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0090 - tipper-end-hexagon.ldr` | result | Closed hexagonal ring of six bricks and twelve tipper ends. | `"on": {"socket_at": [239.79, 12.593, 25.515], "socket_axis": "+Z"}`; 8 undersides fit a host; keep X -280 to 30, Z -154 to 135 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `6061b.dat` | aid | The 2 x 4 x 2 brick alone, showing its recessed side. | a part: `part 6061b` lists its studs and undersides |
| `30022.dat` | aid | One Tipper End alone, showing its wedge shape and studs. | a part: `part 30022` lists its studs and undersides |

Source: [brick.camp 0090](https://brick.camp/entry/tipper-end-hexagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0090",
 "title": "Hexagonal ring from tipper ends and side-recess bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large hexagon frame or ring with studs facing forward. Six 2 x 4 x 2 bricks stand radially, 2 x 4 studs facing forward. Between each pair, two Tipper End pieces back to back make a 60 degree wedge side, their studs plugging into the bricks' recessed long sides.",
 "aliases": ["technique:0090"],
 "families": ["technique", "rings"],
 "subjects": ["hexagon ring", "six sided frame", "large round window frame", "stargate or portal", "spacecraft engine ring", "hub with six spokes", "60 degree angle connection", "honeycomb cell outline"],
 "techniques": ["stud tilt 180", "stud turn 60", "polygon 6"],
 "key_parts": ["30022", "6061b"],
 "section": "0090 - tipper-end-hexagon.ldr",
 "model": "examples/techniques/0090-tipper-end-hexagon/model.mpd",
 "model_sha256": "fea0f96c21aea9f2132c99d8fc7d45ae163832ca132e0c9ee3dc628aefcbece9",
 "parts_digest": "bcf545857422e62f",
 "preview": "examples/techniques/0090-tipper-end-hexagon/image.png",
 "source": "https://brick.camp/entry/tipper-end-hexagon/"
}]
```

# Studs up and down, locked through by a short axle

![Studs up and down, locked through by a short axle](image.png)

- **Need:** studs facing both up and down from one thin central platform
- **How it works:** Two 2x4 Technic plates sit underside to underside, each carrying a 2x2 round plate and a 2x2 plate outward, so the halves mirror each other. One length-2 axle runs through both Technic plates and into the cross holes of both round plates, tying the two halves together.
- **Numbers:** Stud direction flipped 180 degrees. Footprint 80 x 40 LDU; 48 LDU (six plates) from one outer face to the other, plus 4 LDU studs at each end. Axle 40 LDU long.
- **Key parts:** 32062 axle that passes through the middle and locks the two mirrored halves; 4032a round 2x2 plate whose cross hole grips the axle; 3709b 2x4 plate with holes; two back to back form the middle; 3022 outer 2x2 plate that covers the axle end and gives the outward studs
- **Mount:** Studs are free on the top and bottom 2x2 plates and on the outer columns of both middle plates, upper ones facing up and lower ones facing down.
- **Adapt:** Use longer middle plates to widen the wings. A thicker core needs a longer axle; keep the axle end inside the outer plates and the two halves mirrored.
- **Care:** The two middle plates are not joined by studs; only the axle holds the halves together.

## Place it

```json
"assets": ["../../examples/techniques/0163-axle-back-to-back/model.mpd"]

{"id": "axle-back-to-back", "ref": "0163 - assembled-double-sided-core.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-5, 0, -10]}}
```

Its colours: 4 Red, 25 Orange, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0163 - assembled-double-sided-core.ldr` | result | The assembled stack with studs facing up and down. | `"under": {"stud_at": [-5, 0, -10]}`; 4 studs fit a host |
| `0163 - exploded-double-sided-core.ldr` | exploded view | The same seven parts pulled apart to show the axle and layers. | – |

Source: [brick.camp 0163](https://brick.camp/entry/technic-plates-with-axlehole-on-axle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0163",
 "title": "Studs up and down, locked through by a short axle",
 "kind": "technique",
 "scope": "construction",
 "lesson": "studs facing both up and down from one thin central platform. Two 2x4 Technic plates sit underside to underside, each carrying a 2x2 round plate and a 2x2 plate outward, so the halves mirror each other. One length-2 axle runs through both Technic plates and into the cross holes of both round plates, tying the two halves together.",
 "aliases": ["technique:0163"],
 "families": ["technique", "directions"],
 "subjects": ["studs on both sides", "build downwards and upwards at once", "double sided plate", "back to back plates", "reverse stud direction with axle", "SNOT upside down base", "hanging section under a model", "Technic axle through plates"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3022", "32062", "3709b", "4032a"],
 "section": "0163 - assembled-double-sided-core.ldr",
 "model": "examples/techniques/0163-axle-back-to-back/model.mpd",
 "model_sha256": "61333f1928d204619e526de1ab90dd78c954339ad94cdd476c254c40e1717cbb",
 "parts_digest": "ff1c917c4c1e996a",
 "preview": "examples/techniques/0163-axle-back-to-back/image.png",
 "source": "https://brick.camp/entry/technic-plates-with-axlehole-on-axle/"
}]
```

# Large round wall from 1 x 2 and round bricks

![Large round wall from 1 x 2 and round bricks](image.png)

- **Need:** a wide circular brick wall for a tower, pool or arena
- **How it works:** Each course alternates 1 x 2 bricks with 1 x 1 round bricks, which let the straight bricks turn without corners colliding. Every course is turned 12 degrees from the one below, so each brick's studs and sockets meet parts underneath and the circle locks together.
- **Numbers:** 10 bricks and 10 round bricks per course, 36 degrees per pair; courses offset 12 degrees; centre radius about 96 LDU, about 11 studs across; 3 courses, 9 plates (72 LDU) high, 60 parts.
- **Key parts:** 3062b round brick acting as the pivot between straight bricks; 3004 1 x 2 brick forming the ten straight faces of each course
- **Mount:** Top studs and bottom sockets are free all round, studs up; set it on parts at the matching angles or let it sit loose on tiles.
- **Adapt:** Stack more courses keeping the 12 degree turn each time; other diameters need a different count of pairs and may stress the wall slightly.
- **Care:** A linked text notes such large curves can rely on moulding tolerances, stressing the walls slightly.

## Place it

```json
"assets": ["../../examples/techniques/0066-brick-round-ring/model.mpd"]

{"id": "brick-round-ring", "ref": "0066.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [90.18, -24, -5.781], "roll": 12.0}}
```

Its colours: 25 Orange, 14 Yellow, 335 Sand_Red, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0066.ldr` | result | Three course round wall, one repeated unit highlighted in red and pink. | `"on": {"socket_at": [90.18, -24, -5.781], "roll": 12.0}`; 2 undersides fit a host; keep X -99 to 117, Z -10 to 202 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0066](https://brick.camp/entry/brick-1x2-brick-1x1-round-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0066",
 "title": "Large round wall from 1 x 2 and round bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a wide circular brick wall for a tower, pool or arena. Each course alternates 1 x 2 bricks with 1 x 1 round bricks, which let the straight bricks turn without corners colliding. Every course is turned 12 degrees from the one below, so each brick's studs and sockets meet parts underneath and the circle locks together.",
 "aliases": ["technique:0066"],
 "families": ["technique", "rings"],
 "subjects": ["round brick wall", "circular tower", "curved wall without hinges", "well or fountain basin", "silo or water tank", "ten sided ring", "castle turret", "large circle from small bricks"],
 "techniques": ["polygon 10", "circle"],
 "key_parts": ["3004", "3062b"],
 "section": "0066.ldr",
 "model": "examples/techniques/0066-brick-round-ring/model.mpd",
 "model_sha256": "fb85e26aa3c18db9c27d67fde6f66443e853e0bf70b65732097c59ea2a7804d2",
 "parts_digest": "979f234c992dba5c",
 "preview": "examples/techniques/0066-brick-round-ring/image.png",
 "source": "https://brick.camp/entry/brick-1x2-brick-1x1-round-ring/"
}]
```

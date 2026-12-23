# Angled wall on 3-4-5 Pythagorean stud positions

![Angled wall on 3-4-5 Pythagorean stud positions](image.png)

- **Need:** a wall running at an exact angle across the baseplate without stress
- **How it works:** A right triangle with whole-stud sides puts both ends of a slanted brick exactly on studs. A 1 x 6 brick sits on one plate 1 x 1 at each end, 3 studs across and 4 along, so its end studs are 5 studs apart. Hinge bricks at whole-stud pivots set walls at the same angles.
- **Numbers:** 1 x 6 wall: end stud centres 100 LDU apart (dx 60, dz 80), 36.9 / 53.1 degrees, raised one plate (8). Jumper diagonal: 10 LDU sideways per 20 LDU row, 26.57 degrees. Hinge layouts: pivots 100 apart, 36.87 and 53.13 degrees.
- **Key parts:** 3009 slanted 1 x 6 wall; 3024 one-stud pivot under each end; 3794b jumpers giving half-stud steps; 3831 hinge brick base; 3830 hinge brick top that swings to the angle
- **Mount:** End plates or hinge bases stud onto any baseplate or plate; the slanted brick keeps its top studs free. Up is -Y.
- **Adapt:** Use any whole-stud right triangle. Base in studs, diagonal in studs, angles: 4 x 5, 6, 36.9 and 53.1; 6 x 13, 14, 22.6 and 67.4; 9 x 16, 18, 28.1 and 61.9; 8 x 25, 26, 16.3 and 73.7; 21 x 22, 30, 43.6 and 46.4; 13 x 36, 38, 18.9 and 71.1. Studs are counted with both ends, so the distance between end studs is one less. On the 3-4-5 angle every fifth stud meets the grid: a 1 x 16 brick can join two walls that stand in one line.
- **Care:** Only the two end studs hold the slanted brick: leave the studs under its middle off or tile them. In the hinge variants one hinge pair is drawn at another height: seat both on the same level.

## Place it

```json
"assets": ["../../examples/techniques/0112-pythagorean-angled-wall/model.mpd"]

{"id": "pythagorean-angled-wall", "ref": "0112 - pythagorean-angled-wall.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-85, -48, -50]}}
```

Its colours: 4 Red, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0112 - pythagorean-angled-wall.ldr` | result | A 1 x 6 brick at 36.9 degrees on two 1 x 1 plates, 3 studs across and 4 along. | `"on": {"socket_at": [-85, -48, -50]}`; 2 undersides fit a host |
| `0112 - jumper-diagonal.ldr` | variant | 1 x 1 bricks stepping half a stud sideways per row on jumpers, a 26.6 degree diagonal. | `"on": {"socket_at": [35, -48, -10]}`; 7 undersides fit a host |
| `3865.dat` | aid | Baseplate under the wall and the diagonal. | a part: `part 3865` lists its studs and undersides |
| `3865.dat` | aid | Baseplate under the single hinge diagonal. | a part: `part 3865` lists its studs and undersides |
| `0112 - hinge-wall-single-diagonal.ldr` | variant | Two hinge bricks with pivots 80 by 60 LDU apart, so both turn 36.9 degrees and face each other. | `"on": {"socket_at": [-45, -32, -110]}`; 2 undersides fit a host; keep X -47 to 10, Z -71 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `3865.dat` | aid | Baseplate under the hinge corner. | a part: `part 3865` lists its studs and undersides |
| `0112 - hinge-wall-triangle-corner.ldr` | variant | Hinge pivots 100 LDU apart, turned 36.9 and 53.1 degrees, so the two walls meet at a right angle. | `"on": {"socket_at": [-5, -32, -330]}`; 2 undersides fit a host; keep X -98 to 10, Z -10 to 58 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0112](https://brick.camp/entry/pythagoras-twist/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0112",
 "title": "Angled wall on 3-4-5 Pythagorean stud positions",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a wall running at an exact angle across the baseplate without stress. A right triangle with whole-stud sides puts both ends of a slanted brick exactly on studs. A 1 x 6 brick sits on one plate 1 x 1 at each end, 3 studs across and 4 along, so its end studs are 5 studs apart. Hinge bricks at whole-stud pivots set walls at the same angles.",
 "aliases": ["technique:0112"],
 "families": ["technique", "angles"],
 "subjects": ["angled wall", "diagonal wall at odd angle", "pythagorean triangle building", "slanted wall on baseplate", "37 degree wall", "53 degree wall", "off-grid wall without stress", "turned building corner"],
 "techniques": ["stud turn"],
 "key_parts": ["3009", "3024", "3794b", "3830", "3831"],
 "section": "0112 - pythagorean-angled-wall.ldr",
 "model": "examples/techniques/0112-pythagorean-angled-wall/model.mpd",
 "model_sha256": "4df4c7aa2b9ebb831ff739759a610283714ad3a1e14acb75ec9baaa615e2fb30",
 "parts_digest": "daae7a51077b5b7e",
 "preview": "examples/techniques/0112-pythagorean-angled-wall/image.png",
 "source": "https://brick.camp/entry/pythagoras-twist/"
}]
```

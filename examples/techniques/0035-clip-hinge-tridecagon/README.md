# 13-sided ring from clip and handle hinges

![13-sided ring from clip and handle hinges](image.png)

- **Need:** a large near-round 13-sided ring, studs facing inward
- **How it works:** Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 13 of these hinges close into a ring only when every joint turns about 27.7 degrees.
- **Numbers:** 13 sides, about 27.7 degrees per joint; segment centres 57 LDU apart; apothem about 136 outside and 80 inside (to the brick tops); 40 wide (2 studs); 6 parts per segment, 78 in all.
- **Key parts:** 48336 handle plate: the bar at one end of a segment; 60470a two-clip plate: snaps onto the next segment's bar; 3022 2 x 2 plates locking the clip and handle plates into one segment and spacing the brick; 3003 2 x 2 brick on the inner face
- **Mount:** Studs of the inner bricks face the centre; the undersides of the outer plates face outward and are free. The ring axis is horizontal, at 45 degrees to X and Z in the file.
- **Adapt:** Widen by placing rings side by side; keep 13 segments and the hinge spacing, and keep inner layers narrow enough to clear their neighbours.
- **Care:** The angle of a 13-sided ring is not a round number, so the positions are rounded. The clip and bar joints are hinges; the ring holds its shape only once all of them are closed.

## Place it

```json
"assets": ["../../examples/techniques/0035-clip-hinge-tridecagon/model.mpd"]

{"id": "clip-hinge-tridecagon", "ref": "0035 - clip-hinge-tridecagon.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-13.966, 5, 8.576], "roll": 45.0}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0035 - clip-hinge-tridecagon.ldr` | result | Closed 13-sided ring of 13 equal segments hinged clip to handle. | `"on": {"socket_at": [-13.966, 5, 8.576], "roll": 45.0}`; 4 undersides fit a host |
| `0035 - clip-hinge-tridecagon-segment-exploded.ldr` | exploded view | One segment pulled apart to show the layer order. | – |
| `0035 - clip-hinge-tridecagon-segment.ldr` | segment | One assembled segment: plate, clip and handle layer, two plates and a brick. | `"on": {"socket_at": [-140, 5, -141]}`; 4 undersides fit a host |

Source: [brick.camp 0035](https://brick.camp/entry/clip-handle-tridecagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0035",
 "title": "13-sided ring from clip and handle hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large near-round 13-sided ring, studs facing inward. Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 13 of these hinges close into a ring only when every joint turns about 27.7 degrees.",
 "aliases": ["technique:0035"],
 "families": ["technique", "rings"],
 "subjects": ["13 sided ring", "nearly round circle", "large wheel or hoop", "round window frame", "odd number of sides", "circular tower ring", "space station ring", "stargate portal"],
 "techniques": ["stud tilt 28", "stud tilt 55", "stud tilt 83", "stud tilt 111", "stud tilt 138", "stud tilt 166", "polygon 13", "circle"],
 "key_parts": ["3003", "3022", "48336", "60470a"],
 "section": "0035 - clip-hinge-tridecagon.ldr",
 "model": "examples/techniques/0035-clip-hinge-tridecagon/model.mpd",
 "model_sha256": "b3802fca9c278a84870f0dcd44343a97e793c780f18182e3bee9ecf03d99a4cb",
 "parts_digest": "7abadd8ece08c892",
 "preview": "examples/techniques/0035-clip-hinge-tridecagon/image.png",
 "source": "https://brick.camp/entry/clip-handle-tridecagon/"
}]
```

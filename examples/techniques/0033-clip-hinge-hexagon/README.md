# Hexagon ring from clip and handle hinges

![Hexagon ring from clip and handle hinges](image.png)

- **Need:** a small six-sided ring with studs facing inward
- **How it works:** Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 6 of these hinges close into a ring only when every joint turns 60 degrees.
- **Numbers:** 6 sides, 60 degrees per joint; segment centres 50 LDU apart; across flats about 132 outside and 68 inside (plate faces); 40 wide (2 studs); 5 parts per segment, 30 in all.
- **Key parts:** 48336 handle plate: the bar at one end of a segment; 60470a two-clip plate: snaps onto the next segment's bar; 3022 2 x 2 plates locking the clip and handle plates into one segment and capping the inner face
- **Mount:** Studs of the inner (red) plates face the centre; the undersides of the outer plates face outward and are free to take studs. The ring axis is horizontal, at 45 degrees to X and Z in the file.
- **Adapt:** Swap the inner or outer plates for other 2-wide parts that still clear the neighbours; keep six segments and the hinge spacing.
- **Care:** The clip and bar joints are hinges; the ring holds its shape only once all of them are closed.

## Place it

```json
"assets": ["../../examples/techniques/0033-clip-hinge-hexagon/model.mpd"]

{"id": "clip-hinge-hexagon", "ref": "0033 - clip-hinge-hexagon.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-13.171, 8, -0.931], "roll": 45.0}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0033 - clip-hinge-hexagon.ldr` | result | Closed 6-sided ring of 6 equal segments hinged clip to handle. | `"on": {"socket_at": [-13.171, 8, -0.931], "roll": 45.0}`; 4 undersides fit a host |
| `0033 - clip-hinge-hexagon-segment-exploded.ldr` | exploded view | One segment pulled apart to show the layer order. | – |
| `0033 - clip-hinge-hexagon-segment.ldr` | segment | One assembled segment: plate, clip and handle layer and two more plates. | `"on": {"socket_at": [-79, 16, -91]}`; 4 undersides fit a host |

Source: [brick.camp 0033](https://brick.camp/entry/clip-handle-hexagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0033",
 "title": "Hexagon ring from clip and handle hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small six-sided ring with studs facing inward. Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 6 of these hinges close into a ring only when every joint turns 60 degrees.",
 "aliases": ["technique:0033"],
 "families": ["technique", "rings"],
 "subjects": ["hexagon ring", "six sided tube", "hexagonal frame", "nut shape", "hexagonal column or engine", "60 degree angled walls", "small closed polygon", "hex tunnel section"],
 "techniques": ["stud tilt 60", "stud tilt 120", "stud tilt 180", "polygon 6"],
 "key_parts": ["3022", "48336", "60470a"],
 "section": "0033 - clip-hinge-hexagon.ldr",
 "model": "examples/techniques/0033-clip-hinge-hexagon/model.mpd",
 "model_sha256": "eb3143c8e8bd9bdc89ccae9c4e087cc000e02218a3b7f61c1304c2e6051a3ee0",
 "parts_digest": "d6144490d2eac821",
 "preview": "examples/techniques/0033-clip-hinge-hexagon/image.png",
 "source": "https://brick.camp/entry/clip-handle-hexagon/"
}]
```

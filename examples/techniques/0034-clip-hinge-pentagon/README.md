# Pentagon ring from clip and handle hinges

![Pentagon ring from clip and handle hinges](image.png)

- **Need:** a small five-sided ring with studs facing outward
- **How it works:** Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 5 of these hinges close into a ring only when every joint turns 72 degrees.
- **Numbers:** 5 sides, 72 degrees per joint; segment centres 51 LDU apart; apothem about 52 outside and 28 inside (plate faces); 40 wide (2 studs); 4 parts per segment, 20 in all.
- **Key parts:** 48336 handle plate: the bar at one end of a segment; 60470a two-clip plate: snaps onto the next segment's bar; 3022 2 x 2 plates above and below, lock the clip and handle plates into one segment
- **Mount:** Studs of the outer plates face outward on all five sides; the undersides of the inner plates face the centre. The ring axis is horizontal, at 45 degrees to X and Z in the file.
- **Adapt:** Repeat rings side by side for a five-sided column, or decorate the outer studs; keep five segments and the hinge spacing.
- **Care:** The clip and bar joints are hinges; the ring holds its shape only once all of them are closed.

## Place it

```json
"assets": ["../../examples/techniques/0034-clip-hinge-pentagon/model.mpd"]

{"id": "clip-hinge-pentagon", "ref": "0034 - clip-hinge-pentagon.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-83.198, -8, -100.865], "roll": 45.0}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0034 - clip-hinge-pentagon.ldr` | result | Closed 5-sided ring of 5 equal segments hinged clip to handle. | `"under": {"stud_at": [-83.198, -8, -100.865], "roll": 45.0}`; 4 studs fit a host |
| `0034 - clip-hinge-pentagon-segment-exploded.ldr` | exploded view | One segment pulled apart to show the layer order. | – |
| `0034 - clip-hinge-pentagon-segment.ldr` | segment | One assembled segment: plate, clip and handle layer, plate. | `"on": {"socket_at": [-139, 112, -171]}`; 4 undersides fit a host |

Source: [brick.camp 0034](https://brick.camp/entry/clip-handle-pentagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0034",
 "title": "Pentagon ring from clip and handle hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small five-sided ring with studs facing outward. Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 5 of these hinges close into a ring only when every joint turns 72 degrees.",
 "aliases": ["technique:0034"],
 "families": ["technique", "rings"],
 "subjects": ["pentagon ring", "five sided ring", "five sided column", "72 degree angle", "star or flower centre", "small round tank or wheel", "five point frame", "airliner engine or fuselage ring"],
 "techniques": ["stud tilt 72", "stud tilt 144", "polygon 5"],
 "key_parts": ["3022", "48336", "60470a"],
 "section": "0034 - clip-hinge-pentagon.ldr",
 "model": "examples/techniques/0034-clip-hinge-pentagon/model.mpd",
 "model_sha256": "1e14f5287936dcb69bc66f92378e286cad08c20109dde540654a4d2b7aaa6778",
 "parts_digest": "cafcd5358afabbab",
 "preview": "examples/techniques/0034-clip-hinge-pentagon/image.png",
 "source": "https://brick.camp/entry/clip-handle-pentagon/"
}]
```
